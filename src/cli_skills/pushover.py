"""
@file pushover.py
@brief Standard-library Pushover Message API client and local request validation.
@details Implements local CLI argument validation, strict credential loading
         from the canonical user configuration, form-urlencoded HTTPS `POST`
         delivery to `https://api.pushover.net/1/messages.json` using Python
         standard-library `urllib` modules only, Emergency priority (`2`)
         `retry`/`expire` parameters, and secret-safe error reporting without
         automatic retries.
@satisfies DES-228 DES-229 REQ-083 REQ-085 REQ-086 REQ-087 REQ-088 REQ-089
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from . import __version__, schema, settings

## @brief Official Pushover Messages API HTTPS endpoint.
# @satisfies DES-229
PUSHOVER_ENDPOINT = "https://api.pushover.net/1/messages.json"

## @brief Hardcoded Pushover HTTP request timeout in seconds.
# @satisfies DES-229
PUSHOVER_TIMEOUT = 10

## @brief Maximum Pushover title length in characters per API specification.
# @satisfies REQ-085
TITLE_MAX_LENGTH = 250

## @brief Maximum Pushover message length in characters per API specification.
# @satisfies REQ-085
MESSAGE_MAX_LENGTH = 1024

## @brief Minimum allowed Pushover priority level.
# @satisfies REQ-085
PRIORITY_MIN = -2

## @brief Maximum allowed Pushover priority level.
# @satisfies REQ-085
PRIORITY_MAX = 2

## @brief Pushover Emergency priority level requiring `retry` and `expire`.
# @satisfies REQ-087
EMERGENCY_PRIORITY = 2

## @brief Default retry interval in seconds for Emergency priority (`>= 30`).
# @satisfies REQ-087
EMERGENCY_RETRY = 60

## @brief Default expiration window in seconds for Emergency priority (`<= 10800`).
# @satisfies REQ-087
EMERGENCY_EXPIRE = 1800

## @brief Usage string emitted on invalid `pushover` argument count.
# @satisfies REQ-085
USAGE = "Usage: cli-skills pushover <title> <message> [<priority>]"

## @brief Strict ASCII decimal integer pattern for CLI priority parsing.
_STRICT_INT_PATTERN = re.compile(r"-?[0-9]+")


class PushoverUsageError(ValueError):
    """
    @brief Signal invalid `pushover` CLI arguments before any I/O or HTTP call.
    @details Converted by the CLI dispatcher into a stderr diagnostic with exit
             code 2.
    @satisfies REQ-085
    """


class PushoverError(RuntimeError):
    """
    @brief Signal configuration, credential, transport, HTTP, or API errors.
    @details Converted by the CLI dispatcher into a stderr diagnostic with exit
             code 1. Messages never contain `pushover-token` or `pushover-user`.
    @satisfies REQ-086 REQ-089
    """


@dataclass(frozen=True)
class PushoverResult:
    """
    @brief Structured confirmation returned by a successful Pushover delivery.
    @param request {str} Pushover API `request` identifier.
    @param receipt {str | None} Emergency-priority `receipt` identifier when present.
    @satisfies REQ-087 REQ-088
    """

    request: str
    receipt: str | None = None


def parse_priority(raw: str) -> int:
    """
    @brief Parse and range-check one CLI priority string.
    @details Accepts only strict ASCII decimal integers in `-2..2`, rejecting
             booleans, floats, words, whitespace padding, and out-of-range values.
             Complexity: O(len(raw)). Side effects: none.
    @param raw {str} Raw command-line priority argument.
    @return {int} Validated integer priority in `-2..2`.
    @throws {PushoverUsageError} When `raw` is not an integer in `-2..2`.
    @satisfies REQ-085
    """
    if not _STRICT_INT_PATTERN.fullmatch(raw):
        raise PushoverUsageError(
            f"Invalid priority '{raw}': expected an integer in {PRIORITY_MIN}..{PRIORITY_MAX}."
        )
    value = int(raw)
    if value < PRIORITY_MIN or value > PRIORITY_MAX:
        raise PushoverUsageError(
            f"Invalid priority {value}: expected an integer in {PRIORITY_MIN}..{PRIORITY_MAX}."
        )
    return value


def parse_args(args: list[str]) -> tuple[str, str, int | None]:
    """
    @brief Validate positional arguments of the `pushover` command locally.
    @details Enforces arity (2 or 3 positional arguments), non-blank `title`
             (1..250 chars), non-blank `message` (1..1024 chars), and optional
             strict integer `priority` in `-2..2`. Complexity: O(len(title) + len(message)).
             Side effects: none.
    @param args {list[str]} Positional arguments following `pushover`.
    @return {tuple[str, str, int | None]} Validated `(title, message, explicit_priority)`.
    @throws {PushoverUsageError} When arity, title, message, or priority is invalid.
    @satisfies REQ-083 REQ-085
    """
    if len(args) < 2 or len(args) > 3:
        raise PushoverUsageError(USAGE)
    title, message = args[0], args[1]
    if not title.strip():
        raise PushoverUsageError("Pushover title MUST NOT be empty.")
    if len(title) > TITLE_MAX_LENGTH:
        raise PushoverUsageError(
            f"Pushover title exceeds {TITLE_MAX_LENGTH} characters ({len(title)} given)."
        )
    if not message.strip():
        raise PushoverUsageError("Pushover message MUST NOT be empty.")
    if len(message) > MESSAGE_MAX_LENGTH:
        raise PushoverUsageError(
            f"Pushover message exceeds {MESSAGE_MAX_LENGTH} characters ({len(message)} given)."
        )
    priority = parse_priority(args[2]) if len(args) == 3 else None
    return title, message, priority


def load_credentials(home: Path | None = None) -> tuple[str, str, int]:
    """
    @brief Load and strictly validate Pushover settings from user configuration.
    @details Reads `$HOME/.config/cli-skills/config.json` without creating a
             missing file. Existing files MUST be valid JSON conforming to the
             canonical schema. Rejects empty or whitespace-only `pushover-token`
             or `pushover-user` with setup commands in the error message.
             Complexity: O(file size). Side effects: reads configuration file.
    @param home {Path | None} Optional home-directory override.
    @return {tuple[str, str, int]} Validated `(token, user, default_priority)`.
    @throws {PushoverError} When configuration is invalid or credentials are missing.
    @satisfies REQ-086
    """
    path = settings.config_path(home)
    if not path.exists():
        config = schema.default_config()
    else:
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise PushoverError(f"Invalid configuration file '{path}': {exc}") from exc
        try:
            config = schema.validate_config(payload)
        except schema.SchemaError as exc:
            raise PushoverError(f"Invalid configuration file '{path}': {exc}") from exc
    token = config["pushover-token"]
    user = config["pushover-user"]
    priority = config["pushover-priority"]
    missing_token = not isinstance(token, str) or not token.strip()
    missing_user = not isinstance(user, str) or not user.strip()
    if missing_token and missing_user:
        raise PushoverError(
            "Pushover token and user key are not configured. "
            "Set them with 'cli-skills --set Global:pushover-token <token>' "
            "and 'cli-skills --set Global:pushover-user <user>'."
        )
    if missing_token:
        raise PushoverError(
            "Pushover token is not configured. "
            "Set it with 'cli-skills --set Global:pushover-token <token>'."
        )
    if missing_user:
        raise PushoverError(
            "Pushover user key is not configured. "
            "Set it with 'cli-skills --set Global:pushover-user <user>'."
        )
    return token.strip(), user.strip(), int(priority)


def build_payload(
    token: str,
    user: str,
    title: str,
    message: str,
    priority: int,
) -> dict[str, str]:
    """
    @brief Build the Pushover Messages API form-urlencoded field dictionary.
    @details Encodes `priority` as a decimal string and automatically attaches
             `retry="60"` and `expire="1800"` when `priority == 2` (Emergency).
             Complexity: O(1). Side effects: none.
    @param token {str} Pushover application API token.
    @param user {str} Pushover user or group key.
    @param title {str} Notification title (1..250 chars).
    @param message {str} Notification body (1..1024 chars).
    @param priority {int} Effective priority in `-2..2`.
    @return {dict[str, str]} Form fields ready for `urllib.parse.urlencode`.
    @satisfies DES-229 REQ-083 REQ-087
    """
    fields: dict[str, str] = {
        "token": token,
        "user": user,
        "title": title,
        "message": message,
        "priority": str(priority),
    }
    if priority == EMERGENCY_PRIORITY:
        fields["retry"] = str(EMERGENCY_RETRY)
        fields["expire"] = str(EMERGENCY_EXPIRE)
    return fields


def _redact(text: str, secrets: tuple[str, ...]) -> str:
    """
    @brief Replace any occurrence of sensitive credential values in diagnostic text.
    @param text {str} Diagnostic message candidate.
    @param secrets {tuple[str, ...]} Secret strings to redact.
    @return {str} Sanitized diagnostic text.
    @satisfies REQ-089
    """
    sanitized = text
    for secret in secrets:
        if secret:
            sanitized = sanitized.replace(secret, "[REDACTED]")
    return sanitized


def _extract_api_errors(body: bytes) -> list[str]:
    """
    @brief Extract string items from a Pushover JSON error payload when present.
    @param body {bytes} Raw HTTP response body bytes.
    @return {list[str]} Extracted error strings, or empty list when unavailable.
    @satisfies REQ-089
    """
    try:
        decoded = json.loads(body.decode("utf-8", errors="replace"))
    except ValueError:
        return []
    if not isinstance(decoded, dict):
        return []
    raw_errors = decoded.get("errors")
    if not isinstance(raw_errors, list):
        return []
    return [item for item in raw_errors if isinstance(item, str) and item.strip()]


def send_notification(
    token: str,
    user: str,
    title: str,
    message: str,
    priority: int,
) -> PushoverResult:
    """
    @brief Send one Pushover notification over HTTPS using Python stdlib `urllib`.
    @details Issues a single `POST` request to `PUSHOVER_ENDPOINT` with
             `application/x-www-form-urlencoded; charset=utf-8`,
             `Accept: application/json`, `User-Agent: cli-skills/<version>`, and
             a 10-second timeout. Performs no automatic retries on any error and
             redacts `token` and `user` from all raised diagnostics.
             Complexity: O(payload size). Side effects: performs one HTTPS POST.
    @param token {str} Pushover application API token.
    @param user {str} Pushover user or group key.
    @param title {str} Notification title (1..250 chars).
    @param message {str} Notification message (1..1024 chars).
    @param priority {int} Effective priority in `-2..2`.
    @return {PushoverResult} API confirmation containing `request` and optional `receipt`.
    @throws {PushoverError} On HTTP errors, non-1 `status`, malformed JSON, timeout, or network failure.
    @satisfies DES-228 DES-229 REQ-087 REQ-088 REQ-089
    """
    secrets = (token, user)
    fields = build_payload(token, user, title, message, priority)
    body = urlencode(fields).encode("utf-8")
    headers = {
        "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
        "Accept": "application/json",
        "User-Agent": f"cli-skills/{__version__}",
    }
    request = Request(PUSHOVER_ENDPOINT, data=body, headers=headers, method="POST")
    try:
        with urlopen(request, timeout=PUSHOVER_TIMEOUT) as response:  # nosec B310
            raw_body = response.read()
    except HTTPError as exc:
        try:
            error_body = exc.read()
        except OSError:
            error_body = b""
        api_errors = _extract_api_errors(error_body)
        if api_errors:
            detail = "; ".join(api_errors)
            raise PushoverError(_redact(f"Pushover API error (HTTP {exc.code}): {detail}", secrets)) from exc
        reason = exc.reason if exc.reason else "request failed"
        raise PushoverError(_redact(f"Pushover API error (HTTP {exc.code}): {reason}", secrets)) from exc
    except URLError as exc:
        reason = exc.reason if exc.reason else str(exc)
        raise PushoverError(_redact(f"Pushover request failed: {reason}", secrets)) from exc
    except OSError as exc:
        raise PushoverError(_redact(f"Pushover request failed: {exc}", secrets)) from exc

    try:
        payload = json.loads(raw_body.decode("utf-8", errors="replace"))
    except ValueError as exc:
        raise PushoverError("Pushover returned a malformed JSON response.") from exc
    if not isinstance(payload, dict):
        raise PushoverError("Pushover returned a malformed JSON response.")

    status = payload.get("status")
    if status != 1 or isinstance(status, bool):
        raw_errors = payload.get("errors")
        api_errors = (
            [item for item in raw_errors if isinstance(item, str) and item.strip()]
            if isinstance(raw_errors, list)
            else []
        )
        if api_errors:
            detail = "; ".join(api_errors)
            raise PushoverError(_redact(f"Pushover rejected notification: {detail}", secrets))
        raise PushoverError(_redact(f"Pushover rejected notification (status: {status!r}).", secrets))

    request_id = payload.get("request")
    request_text = request_id if isinstance(request_id, str) and request_id else "unknown"
    raw_receipt = payload.get("receipt")
    receipt_text = raw_receipt if isinstance(raw_receipt, str) and raw_receipt else None
    return PushoverResult(request=request_text, receipt=receipt_text)


def send_from_config(
    title: str,
    message: str,
    explicit_priority: int | None = None,
    home: Path | None = None,
) -> PushoverResult:
    """
    @brief Load Pushover credentials from config and deliver one notification.
    @details Uses `Global:pushover-priority` unless `explicit_priority` is given.
             Complexity: O(file size + payload size). Side effects: reads config
             and performs one HTTPS POST.
    @param title {str} Validated notification title.
    @param message {str} Validated notification message.
    @param explicit_priority {int | None} Optional CLI priority overriding config.
    @param home {Path | None} Optional home-directory override.
    @return {PushoverResult} API confirmation containing `request` and optional `receipt`.
    @throws {PushoverError} When config is invalid, credentials are missing, or delivery fails.
    @satisfies DES-228 DES-229 REQ-083 REQ-086 REQ-087 REQ-088 REQ-089
    """
    token, user, configured_priority = load_credentials(home)
    effective_priority = configured_priority if explicit_priority is None else explicit_priority
    return send_notification(token, user, title, message, effective_priority)
