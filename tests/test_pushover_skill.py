"""Bundled `pushover-notify` skill contract, manifest, and lifecycle tests.

@file test_pushover_skill.py
@brief Verify packaging, frontmatter, manifest synchronization, operative
       instructions, and install/show/uninstall lifecycle for `pushover-notify`.
@details HDT static and local-filesystem conformance suite. Validates layout,
         empty `DEBUG.md` placeholder, mandatory YAML frontmatter tags,
         description length bound, `.galias.conf` version rule match,
         `manifest.json` equality with `catalog.build_catalog()`, operative
         contract invariants (exclusive stop-boundary activation, both
         `cli-skills pushover` command forms, argument limits, shell quoting
         and safety, zero credential inspection/disclosure, priority `2`
         emergency restriction, single-attempt/bounded retry failure handling,
         and parseable compliant examples), and isolated install/show/uninstall
         in both plain and `--enable-skills-debug` modes inside ephemeral
         temporary directories.
@satisfies DES-021 DES-022 DES-023 DES-024 DES-203 DES-204 DES-230 DES-231 DES-232 DES-233 DES-234 DES-235 DES-236 REQ-080 REQ-081 REQ-082
"""

from __future__ import annotations

import json
import re
import shlex
import tempfile
import unittest
from pathlib import Path

from cli_skills import __version__, installer, pushover, settings, show
from cli_skills.catalog import (
    DEBUG_FILE,
    MANIFEST_PATH,
    RESOURCES_ROOT,
    SKILL_FILE,
    _parse_frontmatter,
    build_catalog,
    debug_overlay_bytes,
    validate_skill_frontmatter,
    validate_skill_layout,
)
from cli_skills.show import STATUS_MISSING, STATUS_OK, _skill_status
from cli_skills.targets import PiTarget

## @brief Bundled skill name verified by this suite.
SKILL_NAME = "pushover-notify"

## @brief Repository root resolved relative to this test module.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

## @brief Packaged directory of the bundled `pushover-notify` skill.
SKILL_DIR = RESOURCES_ROOT / "skills" / SKILL_NAME

## @brief Packaged `SKILL.md` path for `pushover-notify`.
SKILL_PATH = SKILL_DIR / SKILL_FILE

## @brief Packaged `DEBUG.md` placeholder path for `pushover-notify`.
DEBUG_PATH = SKILL_DIR / DEBUG_FILE

## @brief Maximum portable Agent Skills description length in characters.
MAX_DESCRIPTION_LENGTH = 1024


class PushoverSkillPackagingTests(unittest.TestCase):
    """Level 1: layout, frontmatter, `.galias.conf` version sync, and manifest."""

    def test_layout_and_empty_debug_placeholder(self):
        """
        @brief Verify `pushover-notify` directory layout and 0-byte `DEBUG.md`.
        @details Validates canonical layout with `validate_skill_layout` and
                 asserts `SKILL.md` exists alongside an empty `DEBUG.md`.
        @return {None}
        @expected_output Layout validation passes and `DEBUG.md` has 0 bytes.
        @satisfies DES-203 DES-204 DES-230 DES-236
        """
        self.assertTrue(SKILL_DIR.is_dir())
        self.assertTrue(SKILL_PATH.is_file())
        self.assertTrue(DEBUG_PATH.is_file())
        self.assertIsNone(validate_skill_layout(SKILL_DIR))
        self.assertEqual(DEBUG_PATH.read_bytes(), b"")

    def test_frontmatter_contract_and_version_sync(self):
        """
        @brief Verify `pushover-notify` YAML frontmatter tags and bounds.
        @details Parses and validates frontmatter, checks exact `name`, semver
                 `version == __version__`, description length `<= 1024`, folded
                 `usage: >`, absence of invented `always-on` metadata, and
                 strict single frontmatter match for `.galias.conf`.
        @return {None}
        @expected_output All frontmatter and version-rule assertions pass.
        @satisfies DES-230 DES-231 DES-236
        """
        text = SKILL_PATH.read_text(encoding="utf-8")
        meta = _parse_frontmatter(text)
        validate_skill_frontmatter(SKILL_PATH, meta)
        self.assertEqual(meta["name"], SKILL_NAME)
        self.assertEqual(meta["version"], __version__)
        self.assertLessEqual(len(meta["description"]), MAX_DESCRIPTION_LENGTH)
        self.assertNotIn("always-on", meta)
        self.assertIn("\nusage: >\n", text)
        self.assertTrue(meta["usage"].strip())

        rules = json.loads((REPOSITORY_ROOT / ".galias.conf").read_text(encoding="utf-8"))["ver_rules"]
        pattern = next(rule["regex"] for rule in rules if rule["pattern"] == "src/resources/skills/**/SKILL.md")
        regex = re.compile(pattern)
        self.assertEqual([match.group(1) for match in regex.finditer(text)], [__version__])
        body = text.split("---\n", 2)[2]
        self.assertEqual(regex.findall(body), [])

    def test_manifest_synchronized_with_catalog(self):
        """
        @brief Verify `manifest.json` equals `build_catalog()` and lists `pushover-notify`.
        @details Compares tracked `src/resources/manifest.json` against the
                 generated catalog and checks exact `file`, `name`, and
                 `description` parity with `SKILL.md` frontmatter.
        @return {None}
        @expected_output Exact manifest parity with `pushover-notify` entry.
        @satisfies DES-021 DES-022 DES-023 DES-024 DES-230 DES-236
        """
        generated = build_catalog()
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        self.assertEqual(manifest, generated)

        meta = _parse_frontmatter(SKILL_PATH.read_text(encoding="utf-8"))
        matching = [entry for entry in manifest["skills"] if entry["name"] == SKILL_NAME]
        self.assertEqual(len(matching), 1)
        self.assertEqual(
            matching[0],
            {
                "file": f"skills/{SKILL_NAME}/SKILL.md",
                "name": SKILL_NAME,
                "description": meta["description"],
            },
        )


class PushoverSkillContractTests(unittest.TestCase):
    """Level 1: operative contract invariants in `pushover-notify/SKILL.md`."""

    @classmethod
    def setUpClass(cls):
        cls.text = SKILL_PATH.read_text(encoding="utf-8")
        cls.meta = _parse_frontmatter(cls.text)
        cls.body = cls.text.split("---\n", 2)[2]

    def test_declares_exclusive_stop_boundary_activation_and_exclusions(self):
        """
        @brief Verify exclusive stop-boundary triggers and intermediate-step exclusions.
        @details Asserts frontmatter description, usage, and body mandate
                 activation only before user input/approval or workflow
                 termination and forbid activation during intermediate steps.
        @return {None}
        @expected_output Stop-boundary triggers, exclusions, and host-runtime note present.
        @satisfies DES-231 DES-236
        """
        desc = self.meta["description"]
        self.assertIn("MANDATORY STOP-BOUNDARY NOTIFICATION", desc)
        self.assertIn("Never activate during intermediate autonomous steps", desc)
        self.assertIn("input, clarification, or approval", desc)
        self.assertIn("completing or terminating", desc)

        self.assertIn("intermediate autonomous steps", self.body)
        self.assertIn("subagent-to-parent handoffs", self.body)
        self.assertIn("at most one notification per stop boundary", self.body)
        self.assertIn("host-level lifecycle hooks", self.body)

    def test_documents_both_pushover_command_forms_and_priorities(self):
        """
        @brief Verify both `cli-skills pushover` command forms and priority contract.
        @details Asserts default 2-arg form (`Global:pushover-priority`),
                 explicit 3-arg form (`-2..2`), equivalent `skills pushover`
                 alias note, and emergency priority `2` restriction.
        @return {None}
        @expected_output Both invocation forms, `Global:pushover-priority`,
                 and priority `2` (`retry=60`, `expire=1800`) documented.
        @satisfies DES-232 DES-234 DES-236
        """
        self.assertIn("cli-skills pushover '<title>' '<message>'", self.body)
        self.assertIn("cli-skills pushover '<title>' '<message>' <priority>", self.body)
        self.assertIn("skills pushover", self.body)
        self.assertIn("Global:pushover-priority", self.body)
        self.assertIn("-2..2", self.body)
        self.assertIn("retry=60", self.body)
        self.assertIn("expire=1800", self.body)
        self.assertIn("exclusively for critical emergencies", self.body)

    def test_enforces_input_limits_shell_safety_and_credential_hygiene(self):
        """
        @brief Verify input length limits, shell safety, and zero credential inspection.
        @details Asserts 1-250 title and 1-1024 message bounds, POSIX
                 single-quoting with `'\\''` escaping, ban on substitution and
                 chaining, and ban on inspecting `config.json` or credentials.
        @return {None}
        @expected_output All input, shell-safety, and secret-hygiene clauses present.
        @satisfies DES-233 DES-234 DES-236
        """
        self.assertIn("1 to 250 characters", self.body)
        self.assertIn("1 to 1024 characters", self.body)
        self.assertIn("'\\''", self.body)
        self.assertIn("$(...)", self.body)
        self.assertIn("~/.config/cli-skills/config.json", self.body)
        self.assertIn("cli-skills --get Global:pushover-token", self.body)
        self.assertIn("cli-skills --get Global:pushover-user", self.body)
        self.assertIn("cli-skills --print-raw", self.body)

    def test_specifies_exit_code_retry_and_non_blocking_handoff(self):
        """
        @brief Verify single-attempt exit-1 policy and bounded exit-2 retry.
        @details Asserts exit `0` success path, exit `2` at-most-once retry
                 after fixing local arguments, and exit `1` / missing-binary
                 no-retry non-blocking user handoff.
        @return {None}
        @expected_output All three exit-code branches documented accurately.
        @satisfies DES-235 DES-236
        """
        self.assertIn("Exit `0`", self.body)
        self.assertIn("Exit `2`", self.body)
        self.assertIn("at most once", self.body)
        self.assertIn("Exit `1`", self.body)
        self.assertIn("MUST NOT retry", self.body)
        self.assertIn("non-blocking note", self.body)

    def test_examples_are_shell_parseable_and_accepted_by_pushover_parse_args(self):
        """
        @brief Verify every documented example command passes `pushover.parse_args`.
        @details Extracts concrete `cli-skills pushover` example invocations
                 from Section 7, tokenizes each with `shlex.split`, and
                 validates arguments against `cli_skills.pushover.parse_args`.
        @return {None}
        @expected_output Three valid examples (two 2-arg, one 3-arg priority 1).
        @satisfies DES-232 DES-233 DES-236
        """
        section = self.body.split("## 7. Compliant examples", 1)[1]
        commands = [
            line.strip()
            for line in section.splitlines()
            if line.strip().startswith("cli-skills pushover ")
        ]
        self.assertEqual(len(commands), 3)
        parsed = []
        for command in commands:
            tokens = shlex.split(command)
            self.assertEqual(tokens[:2], ["cli-skills", "pushover"])
            parsed.append(pushover.parse_args(tokens[2:]))
        self.assertEqual([item[2] for item in parsed], [None, None, 1])


class PushoverSkillLifecycleTests(unittest.TestCase):
    """Level 2: isolated install, `show`, and uninstall for `pushover-notify`."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.target = PiTarget()
        self.catalog = build_catalog()
        self.destination = self.target.skills_dir(self.home) / SKILL_NAME

    def test_plain_install_show_and_uninstall_lifecycle(self):
        """
        @brief Verify plain install, `show` status `OK`, and uninstall for `pushover-notify`.
        @details Enables `pi` in an isolated temp home, installs via
                 `install_status_rows(debug_overlay=False)`, verifies bytes,
                 absence of destination `DEBUG.md`, `build_show` reporting `OK`,
                 and clean removal via `uninstall_target` preserving sibling files.
        @return {None}
        @expected_output Installed `SKILL.md` matches packaged bytes; no
                 `DEBUG.md` created; `show` reports `OK`; uninstall removes
                 `pushover-notify` and preserves unrelated files.
        @satisfies DES-203 DES-204 DES-230 DES-236 REQ-080 REQ-082
        """
        settings.save_config({"enabled": ["pi"]}, home=self.home)
        unrelated = self.target.skills_dir(self.home) / "custom-user-note.txt"
        unrelated.parent.mkdir(parents=True, exist_ok=True)
        unrelated.write_text("keep", encoding="utf-8")

        rows, errors = installer.install_status_rows(home=self.home, debug_overlay=False)
        self.assertEqual(errors, [])
        self.assertIn(("Skill", SKILL_NAME, "pi", "yes", "OK"), rows)
        self.assertTrue((self.destination / SKILL_FILE).is_file())
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            SKILL_PATH.read_bytes(),
        )
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_OK)

        report = show.build_show(home=self.home)
        self.assertIn(SKILL_NAME, report)
        self.assertIn(STATUS_OK, report)

        summary = installer.uninstall_target(self.target, self.catalog, home=self.home)
        self.assertGreaterEqual(summary.skills, 3)
        self.assertFalse(self.destination.exists())
        self.assertTrue(unrelated.is_file())
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_MISSING)

    def test_debug_overlay_install_show_and_uninstall_lifecycle(self):
        """
        @brief Verify `--enable-skills-debug` install, `show` status `OK`, and uninstall.
        @details Installs with `debug_overlay=True` via `install_target`,
                 verifies `SKILL.md` equals `debug_overlay_bytes(SKILL_DIR)`,
                 asserts no destination `DEBUG.md`, checks `_skill_status` and
                 `build_show`, and uninstalls cleanly.
        @return {None}
        @expected_output Installed `SKILL.md` equals canonical debug-appended
                 bytes; no destination `DEBUG.md`; `show` reports `OK`;
                 uninstall removes directory.
        @satisfies DES-203 DES-204 DES-230 DES-236 REQ-081 REQ-082
        """
        settings.save_config({"enabled": ["pi"]}, home=self.home)
        summary = installer.install_target(
            self.target,
            self.catalog,
            home=self.home,
            debug_overlay=True,
        )
        self.assertIn(SKILL_NAME, summary.skill_names)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            debug_overlay_bytes(SKILL_DIR),
        )
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_OK)

        report = show.build_show(home=self.home)
        self.assertIn(SKILL_NAME, report)
        self.assertIn(STATUS_OK, report)

        installer.uninstall_target(self.target, self.catalog, home=self.home)
        self.assertFalse(self.destination.exists())


if __name__ == "__main__":
    unittest.main()
