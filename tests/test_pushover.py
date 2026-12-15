"""Unit tests for the `pushover` command and Pushover API client.

@file test_pushover.py
@brief HDT test suite for Pushover argument validation, credential loading, HTTP delivery, and CLI dispatch.
@details Organized from Level 0 atomic parsers/builders through Level 1 client
         delivery to Level 2/3 CLI command dispatch. Every test is deterministic
         and isolated: filesystem writes target ephemeral temporary directories,
         `check_version` is patched, and `pushover.urlopen` is mocked so zero
         real network calls occur.
@satisfies DES-228 DES-229 REQ-007 REQ-008 REQ-009 REQ-034 REQ-083 REQ-084 REQ-085 REQ-086 REQ-087 REQ-088 REQ-089
"""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import tomllib
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs

from cli_skills import __version__, core, pushover, settings

REPOSITORY_ROOT = Path(__file__).resolve().parents[1]


def _make_response(payload: bytes) -> MagicMock:
    """
    @brief Build a context-manager mock mimicking `urllib.request.urlopen`.
    @param payload {bytes} Raw HTTP response body bytes.
    @return {MagicMock} Context manager whose `.read()` returns `payload`.
    """
    response = MagicMock()
    response.read.return_value = payload
    response.__enter__.return_value = response
    response.__exit__.return_value = False
    return response


class PushoverAtomicTests(unittest.TestCase):
    """Level 0: atomic priority parsing, argument validation, and payload building."""

    def test_parse_priority_accepts_valid_range_and_rejects_invalid(self):
        """
        @brief Verify strict integer priority parsing across `-2..2`.
        @expected_output Integers `-2..2` parse cleanly; invalid strings raise `PushoverUsageError`.
        @satisfies REQ-085
        """
        for expected in (-2, -1, 0, 1, 2):
            with self.subTest(expected=expected):
                self.assertEqual(pushover.parse_priority(str(expected)), expected)
        for bad in ("-3", "3", "1.5", "true", "high", "", " 1 ", "+1", "1_0"):
            with self.subTest(bad=bad), self.assertRaises(pushover.PushoverUsageError):
                pushover.parse_priority(bad)

    def test_parse_args_validates_arity_and_lengths(self):
        """
        @brief Verify argument arity, non-blank checks, and Pushover length limits.
        @expected_output 2-arg and 3-arg forms pass at max boundaries (250/1024); violations raise `PushoverUsageError`.
        @satisfies REQ-083 REQ-085
        """
        self.assertEqual(pushover.parse_args(["Title", "Body"]), ("Title", "Body", None))
        self.assertEqual(pushover.parse_args(["T" * 250, "M" * 1024, "-2"]), ("T" * 250, "M" * 1024, -2))
        invalid_cases = (
            [],
            ["only-title"],
            ["t", "m", "0", "extra"],
            ["", "body"],
            ["   ", "body"],
            ["T" * 251, "body"],
            ["title", ""],
            ["title", " \t\n "],
            ["title", "M" * 1025],
            ["title", "body", "3"],
            ["title", "body", "high"],
        )
        for args in invalid_cases:
            with self.subTest(args=args), self.assertRaises(pushover.PushoverUsageError):
                pushover.parse_args(args)

    def test_build_payload_emergency_fields(self):
        """
        @brief Verify Emergency priority (`2`) adds `retry=60` and `expire=1800` while others omit them.
        @expected_output `retry` and `expire` present exclusively for `priority == 2`.
        @satisfies DES-229 REQ-087
        """
        for priority in (-2, -1, 0, 1):
            with self.subTest(priority=priority):
                payload = pushover.build_payload("tok", "usr", "Hi", "Msg", priority)
                self.assertEqual(
                    payload,
                    {"token": "tok", "user": "usr", "title": "Hi", "message": "Msg", "priority": str(priority)},  # nosec B105
                )
        emergency = pushover.build_payload("tok", "usr", "Alert", "Down", 2)
        self.assertEqual(
            emergency,
            {
                "token": "tok",  # nosec B105
                "user": "usr",
                "title": "Alert",
                "message": "Down",
                "priority": "2",
                "retry": "60",
                "expire": "1800",
            },
        )

    def test_pyproject_keeps_zero_runtime_dependencies(self):
        """
        @brief Verify no third-party runtime dependencies were added for Pushover.
        @expected_output `project.dependencies` in `pyproject.toml` is empty.
        @satisfies DES-228
        """
        data = tomllib.loads((REPOSITORY_ROOT / "pyproject.toml").read_text(encoding="utf-8"))
        self.assertEqual(data["project"]["dependencies"], [])


class PushoverClientTests(unittest.TestCase):
    """Level 1: credential loading and HTTPS POST client behavior."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.path = Path(self.temporary.name) / ".config" / "cli-skills" / "config.json"
        patcher = patch.object(settings, "config_path", side_effect=lambda home=None: self.path)
        patcher.start()
        self.addCleanup(patcher.stop)

    def write_config(self, content: str) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(content, encoding="utf-8")

    def test_load_credentials_reports_missing_and_invalid_config(self):
        """
        @brief Verify missing credentials and invalid on-disk configs raise `PushoverError`.
        @expected_output Diagnostics name `--set Global:pushover-token` / `--set Global:pushover-user`.
        @satisfies REQ-086
        """
        with self.assertRaises(pushover.PushoverError) as both_missing:
            pushover.load_credentials()
        self.assertIn("--set Global:pushover-token", str(both_missing.exception))
        self.assertIn("--set Global:pushover-user", str(both_missing.exception))
        self.assertFalse(self.path.exists())

        self.write_config(json.dumps({"enabled": [], "pushover-token": "   ", "pushover-user": "usr1", "pushover-priority": 0}))
        with self.assertRaises(pushover.PushoverError) as tok_missing:
            pushover.load_credentials()
        self.assertIn("--set Global:pushover-token", str(tok_missing.exception))

        self.write_config(json.dumps({"enabled": [], "pushover-token": "tok1", "pushover-user": "", "pushover-priority": 0}))
        with self.assertRaises(pushover.PushoverError) as usr_missing:
            pushover.load_credentials()
        self.assertIn("--set Global:pushover-user", str(usr_missing.exception))

        self.write_config("{broken json")
        with self.assertRaises(pushover.PushoverError):
            pushover.load_credentials()

        self.write_config(json.dumps({"enabled": [], "pushover-token": "tok1", "pushover-user": "usr1", "pushover-priority": 9}))
        with self.assertRaises(pushover.PushoverError):
            pushover.load_credentials()

    def test_send_notification_builds_https_post_request(self):
        """
        @brief Verify HTTPS POST endpoint, headers, timeout, and form encoding.
        @expected_output Exact URL, headers, timeout=10, form fields, and `PushoverResult`.
        @satisfies DES-228 DES-229 REQ-088
        """
        body = json.dumps({"status": 1, "request": "req-abc-123"}).encode("utf-8")
        with patch.object(pushover, "urlopen", return_value=_make_response(body)) as mock_open:
            result = pushover.send_notification("secret-tok", "secret-usr", "Deploy", "Done", 1)
        self.assertEqual(result, pushover.PushoverResult(request="req-abc-123", receipt=None))
        mock_open.assert_called_once()
        request, kwargs = mock_open.call_args.args[0], mock_open.call_args.kwargs
        self.assertEqual(request.full_url, "https://api.pushover.net/1/messages.json")
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(kwargs.get("timeout"), 10)
        headers = {key.lower(): value for key, value in request.header_items()}
        self.assertEqual(headers["content-type"], "application/x-www-form-urlencoded; charset=utf-8")
        self.assertEqual(headers["accept"], "application/json")
        self.assertEqual(headers["user-agent"], f"cli-skills/{__version__}")
        parsed = parse_qs(request.data.decode("utf-8"), keep_blank_values=True)
        self.assertEqual(
            parsed,
            {"token": ["secret-tok"], "user": ["secret-usr"], "title": ["Deploy"], "message": ["Done"], "priority": ["1"]},
        )

    def test_send_notification_errors_no_retry_and_no_secret_leak(self):
        """
        @brief Verify HTTP 4xx/5xx, `status != 1`, network, and JSON errors never retry or leak credentials.
        @expected_output `PushoverError` raised after exactly one `urlopen` call with secrets redacted.
        @satisfies DES-229 REQ-089
        """
        token = "SUPER_SECRET_TOKEN_XYZ"  # nosec B105
        user = "SUPER_SECRET_USER_ABC"

        def make_http_error(code: int, payload: bytes) -> HTTPError:
            return HTTPError(
                url=pushover.PUSHOVER_ENDPOINT,
                code=code,
                msg="Error",
                hdrs={},  # type: ignore[arg-type]
                fp=io.BytesIO(payload),
            )

        error_cases = (
            (
                "http-400",
                make_http_error(
                    400,
                    json.dumps({"status": 0, "errors": [f"application token {token} is invalid"]}).encode("utf-8"),
                ),
                "application token [REDACTED] is invalid",
            ),
            (
                "http-429",
                make_http_error(
                    429,
                    json.dumps({"status": 0, "errors": ["monthly message limit reached"]}).encode("utf-8"),
                ),
                "monthly message limit reached",
            ),
            (
                "http-500",
                make_http_error(500, b"Internal Server Error"),
                "HTTP 500",
            ),
            (
                "url-error",
                URLError(f"timed out for {user}"),
                "timed out for [REDACTED]",
            ),
            (
                "timeout-error",
                TimeoutError("timed out"),
                "timed out",
            ),
        )
        for label, side_effect, expected_fragment in error_cases:
            with self.subTest(case=label), patch.object(pushover, "urlopen", side_effect=side_effect) as mock_open:
                with self.assertRaises(pushover.PushoverError) as caught:
                    pushover.send_notification(token, user, "Title", "Body", 0)
                mock_open.assert_called_once()
                message = str(caught.exception)
                self.assertIn(expected_fragment, message)
                self.assertNotIn(token, message)
                self.assertNotIn(user, message)

        response_cases = (
            ("status-zero", json.dumps({"status": 0, "errors": [f"bad user {user}"]}).encode("utf-8"), "bad user [REDACTED]"),
            ("status-bool", json.dumps({"status": True, "request": "r1"}).encode("utf-8"), "rejected"),
            ("bad-json", b"not-json", "malformed JSON"),
            ("non-object-json", b'["list"]', "malformed JSON"),
        )
        for label, raw_body, expected_fragment in response_cases:
            with self.subTest(case=label), patch.object(pushover, "urlopen", return_value=_make_response(raw_body)) as mock_open:
                with self.assertRaises(pushover.PushoverError) as caught:
                    pushover.send_notification(token, user, "Title", "Body", 0)
                mock_open.assert_called_once()
                message = str(caught.exception)
                self.assertIn(expected_fragment, message)
                self.assertNotIn(token, message)
                self.assertNotIn(user, message)


class PushoverCliTests(unittest.TestCase):
    """Level 2/3: `core.main` CLI dispatch, exit codes, streams, and help text."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.path = Path(self.temporary.name) / ".config" / "cli-skills" / "config.json"
        patcher = patch.object(settings, "config_path", side_effect=lambda home=None: self.path)
        patcher.start()
        self.addCleanup(patcher.stop)
        check = patch.object(core, "check_version")
        check.start()
        self.addCleanup(check.stop)

    def write_credentials(self, token: str = "app-token-1", user: str = "user-key-1", priority: int = 0) -> None:  # nosec B107
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(
                {
                    "enabled": [],
                    "pushover-token": token,
                    "pushover-user": user,
                    "pushover-priority": priority,
                }
            ),
            encoding="utf-8",
        )

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        out = io.StringIO()
        err = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = core.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_cli_two_arg_uses_configured_priority(self):
        """
        @brief Verify 2-arg `pushover` uses `Global:pushover-priority` and prints `request`.
        @expected_output Exit 0, request ID on stdout, empty stderr, configured priority in POST body.
        @satisfies REQ-083 REQ-088
        """
        self.write_credentials(priority=-1)
        payload = json.dumps({"status": 1, "request": "req-2arg"}).encode("utf-8")
        with patch.object(pushover, "urlopen", return_value=_make_response(payload)) as mock_open:
            code, out, err = self.run_cli("pushover", "Build", "Passed")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("req-2arg", out)
        parsed = parse_qs(mock_open.call_args.args[0].data.decode("utf-8"))
        self.assertEqual(parsed["priority"], ["-1"])
        self.assertNotIn("retry", parsed)
        self.assertNotIn("expire", parsed)

    def test_cli_three_arg_overrides_priority_and_emergency_prints_receipt(self):
        """
        @brief Verify 3-arg `pushover` overrides priority and Emergency (`2`) sends `retry`/`expire` and prints `receipt`.
        @expected_output Exit 0, `request` and `receipt` on stdout, `retry=60` and `expire=1800` in POST body.
        @satisfies REQ-083 REQ-087 REQ-088
        """
        self.write_credentials(priority=0)
        payload = json.dumps({"status": 1, "request": "req-emg", "receipt": "rcpt-999"}).encode("utf-8")
        with patch.object(pushover, "urlopen", return_value=_make_response(payload)) as mock_open:
            code, out, err = self.run_cli("pushover", "Outage", "Service down", "2")
        self.assertEqual((code, err), (0, ""))
        self.assertIn("req-emg", out)
        self.assertIn("rcpt-999", out)
        parsed = parse_qs(mock_open.call_args.args[0].data.decode("utf-8"))
        self.assertEqual(parsed["priority"], ["2"])
        self.assertEqual(parsed["retry"], ["60"])
        self.assertEqual(parsed["expire"], ["1800"])

    def test_cli_validation_errors_exit_two_without_http(self):
        """
        @brief Verify invalid arity, title, message, and priority exit 2 without HTTP calls.
        @expected_output Exit 2, empty stdout, diagnostic on stderr, zero `urlopen` calls.
        @satisfies REQ-085
        """
        self.write_credentials()
        cases = (
            ("pushover",),
            ("pushover", "only-title"),
            ("pushover", "t", "m", "0", "extra"),
            ("pushover", "", "msg"),
            ("pushover", "   ", "msg"),
            ("pushover", "T" * 251, "msg"),
            ("pushover", "title", ""),
            ("pushover", "title", "M" * 1025),
            ("pushover", "title", "msg", "3"),
            ("pushover", "title", "msg", "-3"),
            ("pushover", "title", "msg", "1.5"),
            ("pushover", "title", "msg", "high"),
        )
        for args in cases:
            with self.subTest(args=args), patch.object(pushover, "urlopen") as mock_open:
                code, out, err = self.run_cli(*args)
                self.assertEqual(code, 2)
                self.assertEqual(out, "")
                self.assertTrue(err.strip())
                mock_open.assert_not_called()

    def test_cli_missing_credentials_exit_one_without_http(self):
        """
        @brief Verify missing credentials fail with exit 1, setup hints on stderr, and no HTTP calls.
        @expected_output Exit 1, empty stdout, `--set Global:pushover-*` hint on stderr, zero HTTP calls.
        @satisfies REQ-086
        """
        with patch.object(pushover, "urlopen") as mock_open:
            code, out, err = self.run_cli("pushover", "Title", "Message")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("--set Global:pushover-token", err)
        self.assertIn("--set Global:pushover-user", err)
        mock_open.assert_not_called()

    def test_cli_http_error_exits_one_without_leaking_secrets(self):
        """
        @brief Verify API failure via CLI exits 1 on stderr without exposing credentials.
        @expected_output Exit 1, empty stdout, error on stderr, no `token`/`user` values in stderr.
        @satisfies REQ-089
        """
        token = "TOK_SENSITIVE_12345"  # nosec B105
        user = "USR_SENSITIVE_67890"
        self.write_credentials(token=token, user=user)
        err_body = json.dumps({"status": 0, "errors": [f"invalid token {token} for {user}"]}).encode("utf-8")
        http_err = HTTPError(
            url=pushover.PUSHOVER_ENDPOINT,
            code=400,
            msg="Bad Request",
            hdrs={},  # type: ignore[arg-type]
            fp=io.BytesIO(err_body),
        )
        with patch.object(pushover, "urlopen", side_effect=http_err) as mock_open:
            code, out, err = self.run_cli("pushover", "Title", "Message")
        self.assertEqual(code, 1)
        self.assertEqual(out, "")
        self.assertIn("HTTP 400", err)
        self.assertNotIn(token, err)
        self.assertNotIn(user, err)
        mock_open.assert_called_once()

    def test_cli_help_and_pushover_specific_help(self):
        """
        @brief Verify `pushover --help` and full help template entries.
        @expected_output Exit 0 for `pushover --help` and `pushover` listed under `Commands:`.
        @satisfies REQ-007 REQ-008 REQ-009 REQ-034 REQ-084
        """
        with patch.object(pushover, "urlopen") as mock_open:
            code, out, err = self.run_cli("pushover", "--help")
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(out, "pushover - Send a Pushover notification message.\n")
        mock_open.assert_not_called()

        for args in ((), ("--help",)):
            with self.subTest(args=args):
                code, out, err = self.run_cli(*args)
                self.assertEqual((code, err), (0, ""))
                self.assertIn(
                    "Commands:\n  pushover <title> <message> [<priority>] - Send a Pushover notification message.",
                    out,
                )


if __name__ == "__main__":
    unittest.main()
