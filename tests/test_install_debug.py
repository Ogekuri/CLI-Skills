"""Debug-overlay installation unit tests: canonical overlay bytes, layout validation, tree synchronization, status comparison, and CLI dispatch."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cli_skills import catalog, core, installer
from cli_skills.catalog import (
    DEBUG_FILE,
    SKILL_FILE,
    debug_overlay_bytes,
    validate_skill_layout,
)
from cli_skills.show import STATUS_MISSING, STATUS_OK, STATUS_STALE, _skill_status
from cli_skills.targets import PiTarget, sync_skill_tree


def make_skill(root, name="demo", overlay=True):
    """@brief Create a packaged skill fixture directory and return its path."""
    skill = root / "skills" / name
    skill.mkdir(parents=True)
    (skill / SKILL_FILE).write_text("# demo\n\nBody text.\n", encoding="utf-8")
    if overlay:
        (skill / DEBUG_FILE).write_text("# demo debug overlay\n", encoding="utf-8")
    return skill


class DebugOverlayBytesTests(unittest.TestCase):
    """Level 1: `debug_overlay_bytes` canonical combine algorithm."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_appends_overlay_after_single_blank_line(self):
        """
        @brief Verify the canonical debug-appended SKILL.md bytes.
        @details Builds a packaged skill with SKILL.md ending in one newline
                 and asserts the combined bytes equal the skill bytes, one
                 blank line, and the verbatim overlay bytes.
        @return {None}
        @expected_output Combined bytes `skill + b"\\n" + overlay_bytes`.
        @satisfies DES-217 REQ-081
        """
        skill = make_skill(self.root)
        expected = (skill / SKILL_FILE).read_bytes() + b"\n" + (skill / DEBUG_FILE).read_bytes()
        self.assertEqual(debug_overlay_bytes(skill), expected)

    def test_normalizes_skill_without_trailing_newline(self):
        """
        @brief Verify newline normalization before overlay append.
        @details Writes a SKILL.md without trailing newline and asserts the
                 combined bytes insert exactly one newline plus one blank
                 line before the overlay.
        @return {None}
        @expected_output Combined bytes `skill.rstrip + b"\\n\\n" + overlay_bytes`.
        @satisfies DES-217
        """
        skill = make_skill(self.root)
        (skill / SKILL_FILE).write_bytes(b"# demo")
        expected = b"# demo\n\n" + (skill / DEBUG_FILE).read_bytes()
        self.assertEqual(debug_overlay_bytes(skill), expected)

    def test_bundled_eatspot_discovery_packages_overlay(self):
        """
        @brief Verify bundled skills package their DEBUG.md overlay or placeholder.
        @details Builds the real bundled catalog and asserts the
                 eatspot-discovery entry exists with a non-empty DEBUG.md and
                 both prompt-skill-architect and pushover-notify carry empty
                 DEBUG.md placeholders.
        @return {None}
        @expected_output eatspot-discovery and pushover-notify catalog entries
                 present; DEBUG.md files satisfy empty/non-empty invariants.
        @satisfies DES-203 DES-204 DES-205 DES-230 DES-236
        """
        names = {entry["name"] for entry in catalog.build_catalog()["skills"]}
        self.assertIn("eatspot-discovery", names)
        self.assertIn("pushover-notify", names)
        bundled = catalog.RESOURCES_ROOT / "skills" / "eatspot-discovery"
        overlay = (bundled / DEBUG_FILE).read_bytes()
        self.assertIn(b"DEBUG Overlay", overlay)
        placeholder = catalog.RESOURCES_ROOT / "skills" / "prompt-skill-architect" / DEBUG_FILE
        self.assertEqual(placeholder.read_bytes(), b"")
        pushover_placeholder = catalog.RESOURCES_ROOT / "skills" / "pushover-notify" / DEBUG_FILE
        self.assertEqual(pushover_placeholder.read_bytes(), b"")


class ValidateSkillLayoutTests(unittest.TestCase):
    """Level 1: `validate_skill_layout` root-file acceptance."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_accepts_debug_file_at_skill_root(self):
        """
        @brief Verify DEBUG.md is a canonical skill-root file.
        @details Validates a skill directory holding SKILL.md and DEBUG.md.
        @return {None}
        @expected_output No exception raised.
        @satisfies DES-067 DES-203
        """
        skill = make_skill(self.root)
        self.assertIsNone(validate_skill_layout(skill))

    def test_rejects_unknown_root_file(self):
        """
        @brief Verify a non-canonical root file is still rejected.
        @details Adds EXTRA.md to the skill root and expects SkillLayoutError.
        @return {None}
        @expected_exception SkillLayoutError
        @satisfies DES-067 DES-073
        """
        skill = make_skill(self.root)
        (skill / "EXTRA.md").write_text("x", encoding="utf-8")
        with self.assertRaises(catalog.SkillLayoutError):
            validate_skill_layout(skill)


class SyncSkillTreeTests(unittest.TestCase):
    """Level 2: `sync_skill_tree` debug-overlay installation modes."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = make_skill(self.root, name="demo")
        self.destination = self.root / "installed" / "demo"

    def test_plain_install_excludes_debug_file(self):
        """
        @brief Verify DEBUG.md is not installed without the overlay option.
        @details Synchronizes with `debug_overlay=False` after planting a
                 stale destination DEBUG.md.
        @return {None}
        @expected_output Plain SKILL.md installed; destination DEBUG.md
                 pruned in both modes.
        @satisfies REQ-080 DES-057
        """
        self.destination.mkdir(parents=True)
        (self.destination / DEBUG_FILE).write_text("stale", encoding="utf-8")
        sync_skill_tree(self.source, self.destination, debug_overlay=False)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            (self.source / SKILL_FILE).read_bytes(),
        )

    def test_overlay_install_appends_debug_to_skill(self):
        """
        @brief Verify DEBUG.md is appended to the installed SKILL.md.
        @details Synchronizes with `debug_overlay=True` and asserts the
                 canonical combined bytes and absence of a destination
                 DEBUG.md.
        @return {None}
        @expected_output SKILL.md equals `debug_overlay_bytes(source)`; no
                 destination DEBUG.md.
        @satisfies REQ-081 DES-217
        """
        sync_skill_tree(self.source, self.destination, debug_overlay=True)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            debug_overlay_bytes(self.source),
        )

    def test_overlay_install_without_debug_file_installs_plain_skill(self):
        """
        @brief Verify skills without DEBUG.md install identically in both modes.
        @details Synchronizes an overlay-less skill with
                 `debug_overlay=True`.
        @return {None}
        @expected_output SKILL.md equals the packaged bytes.
        @satisfies REQ-081
        """
        source = make_skill(self.root, name="plain", overlay=False)
        destination = self.root / "installed" / "plain"
        sync_skill_tree(source, destination, debug_overlay=True)
        self.assertEqual(
            (destination / SKILL_FILE).read_bytes(),
            (source / SKILL_FILE).read_bytes(),
        )


class InstallTargetTests(unittest.TestCase):
    """Level 2: `install_target` forwards the debug-overlay mode."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.resources = self.root / "resources"
        self.source = make_skill(self.resources, name="demo")
        self.catalog = {"skills": [{"file": "skills/demo/SKILL.md"}]}
        self.home = self.root / "home"
        self.destination = self.home / ".pi" / "agent" / "skills" / "demo"

    def test_install_target_plain_mode(self):
        """
        @brief Verify install_target installs the plain skill tree.
        @details Calls install_target without the overlay option.
        @return {None}
        @expected_output Plain SKILL.md installed; no destination DEBUG.md.
        @satisfies REQ-080
        """
        summary = installer.install_target(PiTarget(), self.catalog, resources_root=self.resources, home=self.home)
        self.assertEqual(summary.skills, 1)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            (self.source / SKILL_FILE).read_bytes(),
        )

    def test_install_target_overlay_mode(self):
        """
        @brief Verify install_target appends the overlay when enabled.
        @details Calls install_target with `debug_overlay=True`.
        @return {None}
        @expected_output SKILL.md equals the canonical debug-appended bytes.
        @satisfies REQ-081
        """
        installer.install_target(
            PiTarget(), self.catalog, resources_root=self.resources, home=self.home, debug_overlay=True
        )
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(
            (self.destination / SKILL_FILE).read_bytes(),
            debug_overlay_bytes(self.source),
        )

    def test_install_status_rows_forward_overlay_mode(self):
        """
        @brief Verify install_status_rows forwards the mode to every adapter.
        @details Enables `pi` in a temporary configuration, patches
                 `install_target`, and runs both modes against the real
                 bundled catalog.
        @return {None}
        @expected_output Both calls receive `debug_overlay` equal to the
                 requested mode and exit rows report OK.
        @satisfies REQ-080 REQ-081
        """
        from cli_skills.settings import save_config

        home = self.root / "cfg"
        save_config({"enabled": ["pi"]}, home=home)
        for mode in (False, True):
            with patch.object(installer, "install_target", return_value=installer.InstallSummary(cli="pi", skills=1, skill_names=("demo",))) as install:
                rows, errors = installer.install_status_rows(home=home, debug_overlay=mode)
            self.assertEqual(errors, [])
            self.assertTrue(rows)
            self.assertEqual(install.call_args.kwargs.get("debug_overlay"), mode)


class SkillStatusTests(unittest.TestCase):
    """Level 2: `_skill_status` acceptance of both installation modes."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = make_skill(self.root, name="demo")
        self.destination = self.root / "installed" / "demo"

    def test_plain_install_reports_ok(self):
        """
        @brief Verify a plain installation reports OK.
        @details Synchronizes without overlay, then compares.
        @return {None}
        @expected_output Status `OK`.
        @satisfies REQ-040 REQ-082
        """
        sync_skill_tree(self.source, self.destination)
        self.assertEqual(_skill_status(self.source, self.destination), STATUS_OK)

    def test_overlay_install_reports_ok(self):
        """
        @brief Verify a debug-overlay installation reports OK.
        @details Synchronizes with `debug_overlay=True` and compares against
                 the packaged directory.
        @return {None}
        @expected_output Status `OK` for the debug-appended SKILL.md variant.
        @satisfies REQ-082 DES-217
        """
        sync_skill_tree(self.source, self.destination, debug_overlay=True)
        self.assertEqual(_skill_status(self.source, self.destination), STATUS_OK)

    def test_modified_skill_reports_stale_and_missing_reports_missing(self):
        """
        @brief Verify STALE and MISSING outcomes stay intact.
        @details Compares a modified destination SKILL.md and an absent
                 destination directory.
        @return {None}
        @expected_output `STALE` for modified content; `MISSING` for an
                 absent destination.
        @satisfies REQ-040
        """
        self.destination.mkdir(parents=True)
        (self.destination / SKILL_FILE).write_text("different", encoding="utf-8")
        self.assertEqual(_skill_status(self.source, self.destination), STATUS_STALE)
        self.assertEqual(
            _skill_status(self.source, self.root / "installed" / "ghost"),
            STATUS_MISSING,
        )


class InstallDispatchTests(unittest.TestCase):
    """Level 3: `main` dispatch of the `--enable-skills-debug` option."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)

    def test_install_dispatches_without_overlay(self):
        """
        @brief Verify plain `install` runs without the overlay mode.
        @details Patches the release check and `install_status_rows`.
        @return {None}
        @expected_output Exit code 0; `debug_overlay=False` forwarded.
        @satisfies REQ-078 REQ-080
        """
        with patch.object(core, "check_version"), patch.object(
            core, "install_status_rows", return_value=([], [])
        ) as rows, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(core.main(["install"]), 0)
        self.assertEqual(rows.call_args.kwargs.get("debug_overlay"), False)

    def test_install_enable_skills_debug_dispatches_overlay(self):
        """
        @brief Verify `install --enable-skills-debug` enables the overlay.
        @details Patches the release check and `install_status_rows`.
        @return {None}
        @expected_output Exit code 0; `debug_overlay=True` forwarded.
        @satisfies REQ-078 REQ-081
        """
        with patch.object(core, "check_version"), patch.object(
            core, "install_status_rows", return_value=([], [])
        ) as rows, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(core.main(["install", "--enable-skills-debug"]), 0)
        self.assertEqual(rows.call_args.kwargs.get("debug_overlay"), True)

    def test_enable_skills_debug_outside_install_is_usage_error(self):
        """
        @brief Verify `--enable-skills-debug` outside `install` is rejected.
        @details Patches the release check; expects exit code 2 for the
                 standalone option and for unknown install arguments.
        @return {None}
        @expected_output Exit code 2 for every rejected form.
        @satisfies REQ-079
        """
        with patch.object(core, "check_version"), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(core.main(["--enable-skills-debug"]), 2)
            self.assertEqual(core.main(["install", "--bogus"]), 2)
            self.assertEqual(core.main(["install", "--enable-skills-debug", "extra"]), 2)
            self.assertEqual(core.main(["show", "--enable-skills-debug"]), 2)

    def test_install_help_documents_the_option(self):
        """
        @brief Verify help surfaces document the debug option.
        @details Asserts the full template and the command-specific help
                 mention `--enable-skills-debug`.
        @return {None}
        @expected_output Both help outputs contain `--enable-skills-debug`.
        @satisfies DES-089
        """
        self.assertIn("--enable-skills-debug", core.HELP)
        with patch.object(core, "check_version"), contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(core.main(["install", "--help"]), 0)
        self.assertIn("--enable-skills-debug", output.getvalue())


if __name__ == "__main__":
    unittest.main()
