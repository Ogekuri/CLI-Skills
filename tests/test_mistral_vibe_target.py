"""
@file test_mistral_vibe_target.py
@brief Registry, adapter, schema, orchestration, and CLI dispatch tests for the `mistral-vibe` target.
@details Level 0 tests exercise the canonical supported-name set derived from
         the adapter registry. Level 1 tests exercise `MistralVibeTarget`
         destination resolution, installation, and removal. Level 2 tests
         exercise target installation, target uninstallation, and enabled
         orchestration over a temporary home directory. Level 3 tests exercise
         `enable`, `disable`, `--set`, and `install` dispatch with the
         configuration file and the platform home redirected into temporary
         directories. Every test is deterministic and isolated: the real home
         directory is never read or written, packaged resources are only read,
         and no network access is performed.
@satisfies DES-237 DES-238
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from cli_skills import core, installer, schema, settings, show
from cli_skills.catalog import RESOURCES_ROOT, build_catalog
from cli_skills.targets import TARGETS, MistralVibeTarget, resolve_target

## @brief Canonical configuration name of the Mistral Vibe adapter under test.
CLI = "mistral-vibe"

## @brief Expected registry order: every supported CLI name in alphabetical order.
EXPECTED_CLIS = (
    "antigravity",
    "claude",
    "codex",
    "copilot",
    "mistral-vibe",
    "openclaw",
    "opencode",
    "pi",
)


def make_catalog(skills):
    """@brief Build a manifest catalog fixture with skill entries only."""
    return {"skills": list(skills)}


def demo_catalog():
    """@brief Build a one-skill manifest catalog fixture rooted at `skills/demo`."""
    return make_catalog([{"file": "skills/demo/SKILL.md", "name": "demo"}])


class SupportedNameTests(unittest.TestCase):
    """Level 0: `mistral-vibe` is a canonical supported CLI name."""

    def test_registry_lists_mistral_vibe_in_alphabetical_order(self):
        """
        @brief Verify the adapter registry registers `mistral-vibe` in alphabetical key order.
        @expected_output `TARGETS` keys equal the eight canonical names sorted alphabetically with `mistral-vibe` after `copilot`.
        @satisfies DES-238 DES-092
        """
        self.assertEqual(tuple(TARGETS), EXPECTED_CLIS)
        self.assertEqual(TARGETS[CLI].name, CLI)
        self.assertIsInstance(TARGETS[CLI], MistralVibeTarget)

    def test_resolve_target_accepts_canonical_name_only(self):
        """
        @brief Verify `resolve_target` resolves the canonical name with normalization and rejects aliases.
        @expected_output `mistral-vibe` and its padded mixed-case spelling resolve to the `MistralVibeTarget` instance; `vibe` resolves to `None`.
        @satisfies DES-238 REQ-026
        """
        for name in (CLI, " Mistral-Vibe "):
            with self.subTest(name=name):
                self.assertIs(resolve_target(name), TARGETS[CLI])
        self.assertIsNone(resolve_target("vibe"))

    def test_schema_exposes_mistral_vibe_as_enabled_choice(self):
        """
        @brief Verify the `Global:enabled` schema accepts `mistral-vibe` with its English meaning.
        @expected_output `SUPPORTED_CLIS`, `ENABLED_ITEM.choices`, and `CLI_MEANINGS` keys carry the registry order, the meaning is `Mistral Vibe CLI`, and validation accepts the enabled value.
        @satisfies DES-238 DES-108 DES-125
        """
        self.assertEqual(schema.SUPPORTED_CLIS, EXPECTED_CLIS)
        self.assertEqual(schema.ENABLED_ITEM.choices, EXPECTED_CLIS)
        self.assertEqual(tuple(schema.CLI_MEANINGS), EXPECTED_CLIS)
        self.assertEqual(schema.CLI_MEANINGS[CLI], "Mistral Vibe CLI")
        self.assertIn(CLI, schema.CLI_CONSTRAINTS)
        self.assertEqual(
            schema.validate_config({"enabled": [CLI]}),
            {**schema.default_config(), "enabled": [CLI]},
        )


class MistralVibeAdapterTests(unittest.TestCase):
    """Level 1: `MistralVibeTarget` destination resolution, installation, and removal."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "home"
        self.target = MistralVibeTarget()
        self.source = self.root / "package" / "demo"
        (self.source / "references").mkdir(parents=True)
        (self.source / "SKILL.md").write_text("---\nname: \"demo\"\n---\nBody\n", encoding="utf-8")
        (self.source / "DEBUG.md").write_text("Debug overlay\n", encoding="utf-8")
        (self.source / "references" / "notes.md").write_text("Notes\n", encoding="utf-8")

    def test_skills_dir_resolves_vibe_home(self):
        """
        @brief Verify the adapter resolves `$HOME/.vibe/skills` without creating it.
        @expected_output `skills_dir(home)` equals `<home>/.vibe/skills` and no path exists before installation.
        @satisfies DES-237
        """
        self.assertEqual(self.target.skills_dir(self.home), self.home / ".vibe" / "skills")
        self.assertFalse((self.home / ".vibe").exists())

    def test_skills_dir_defaults_to_platform_home(self):
        """
        @brief Verify the adapter derives the destination from `Path.home()` when no override is given.
        @expected_output `skills_dir()` equals the patched home joined with `.vibe/skills`.
        @satisfies DES-237 DES-049
        """
        with patch.object(Path, "home", return_value=self.home):
            self.assertEqual(self.target.skills_dir(), self.home / ".vibe" / "skills")

    def test_install_skills_writes_vibe_skill_directory(self):
        """
        @brief Verify installation writes each skill directory under `~/.vibe/skills`.
        @expected_output One processed skill; `SKILL.md` and the support file under `<home>/.vibe/skills/demo` match the package bytes and no `DEBUG.md` is installed.
        @satisfies DES-237 DES-055 REQ-080
        """
        installed = self.target.install_skills([self.source], home=self.home)
        destination = self.home / ".vibe" / "skills" / "demo"
        self.assertEqual(installed, 1)
        self.assertEqual((destination / "SKILL.md").read_bytes(), (self.source / "SKILL.md").read_bytes())
        self.assertEqual(
            (destination / "references" / "notes.md").read_bytes(),
            (self.source / "references" / "notes.md").read_bytes(),
        )
        self.assertFalse((destination / "DEBUG.md").exists())

    def test_remove_skills_deletes_managed_directory_only(self):
        """
        @brief Verify removal deletes the managed skill directory and preserves siblings.
        @expected_output One processed name; the managed directory is gone and the sibling directory remains.
        @satisfies DES-237 REQ-048 REQ-051
        """
        self.target.install_skills([self.source], home=self.home)
        sibling = self.target.skills_dir(self.home) / "keep"
        sibling.mkdir()
        removed = self.target.remove_skills(["demo"], home=self.home)
        self.assertEqual(removed, 1)
        self.assertFalse((self.target.skills_dir(self.home) / "demo").exists())
        self.assertTrue(sibling.is_dir())


class MistralVibeOrchestrationTests(unittest.TestCase):
    """Level 2: target and enabled orchestration over a temporary home."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.home = self.root / "home"
        self.resources = self.root / "resources"
        skill = self.resources / "skills" / "demo"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("demo", encoding="utf-8")
        (skill / "DEBUG.md").write_text("", encoding="utf-8")
        self.vibe_skills = self.home / ".vibe" / "skills"

    def test_install_target_writes_vibe_home(self):
        """
        @brief Verify `install_target` synchronizes the manifest skill into the Vibe skills directory.
        @expected_output Summary `(mistral-vibe, 1, ("demo",))` and `demo/SKILL.md` present under `<home>/.vibe/skills` without `DEBUG.md`.
        @satisfies DES-237 DES-238 REQ-029 DES-055 REQ-080
        """
        summary = installer.install_target(
            MistralVibeTarget(), demo_catalog(), resources_root=self.resources, home=self.home
        )
        self.assertEqual((summary.cli, summary.skills, summary.skill_names), (CLI, 1, ("demo",)))
        self.assertTrue((self.vibe_skills / "demo" / "SKILL.md").is_file())
        self.assertFalse((self.vibe_skills / "demo" / "DEBUG.md").exists())

    def test_uninstall_target_removes_vibe_home_skills_only(self):
        """
        @brief Verify `uninstall_target` removes the manifest skill and preserves unmanaged directories.
        @expected_output Summary `(mistral-vibe, 1)`; `demo` is gone and the sibling `keep` remains.
        @satisfies DES-237 DES-238 REQ-047 REQ-048 REQ-051
        """
        installer.install_target(
            MistralVibeTarget(), demo_catalog(), resources_root=self.resources, home=self.home
        )
        (self.vibe_skills / "keep").mkdir()
        summary = installer.uninstall_target(
            MistralVibeTarget(), demo_catalog(), resources_root=self.resources, home=self.home
        )
        self.assertEqual((summary.cli, summary.skills), (CLI, 1))
        self.assertFalse((self.vibe_skills / "demo").exists())
        self.assertTrue((self.vibe_skills / "keep").is_dir())

    def test_enabled_orchestration_uses_vibe_home(self):
        """
        @brief Verify `install_status_rows` and `uninstall_enabled` process every manifest skill for `mistral-vibe`.
        @expected_output One `OK` row per manifest skill for `mistral-vibe` with no errors; skill directories appear under `<home>/.vibe/skills` and disappear after uninstallation.
        @satisfies DES-237 DES-238 REQ-029 REQ-030 REQ-047 REQ-054 REQ-057
        """
        settings.save_config({"enabled": [CLI]}, self.home)
        names = [entry["name"] for entry in build_catalog()["skills"]]
        directories = [Path(entry["file"]).parent.name for entry in build_catalog()["skills"]]
        self.assertTrue(names)
        rows, errors = installer.install_status_rows(home=self.home)
        self.assertEqual(rows, [("Skill", name, CLI, "yes", "OK") for name in names])
        self.assertEqual(errors, [])
        for directory in directories:
            self.assertTrue((self.vibe_skills / directory / "SKILL.md").is_file(), directory)
        summaries, errors = installer.uninstall_enabled(home=self.home)
        self.assertEqual([(summary.cli, summary.skills) for summary in summaries], [(CLI, len(names))])
        self.assertEqual(errors, [])
        for directory in directories:
            self.assertFalse((self.vibe_skills / directory).exists(), directory)

    def test_show_lists_mistral_vibe_with_vibe_path(self):
        """
        @brief Verify the `show` report lists `mistral-vibe` alphabetically with its home-relative skills path.
        @expected_output The enabled `mistral-vibe` row is `("mistral-vibe", "yes", ".vibe/skills")`, the CLI names are sorted, and the rendered report carries the enabled row.
        @satisfies DES-237 DES-238 REQ-038 DES-092
        """
        settings.save_config({"enabled": [CLI]}, self.home)
        config = settings.load_config(self.home)
        rows = show._cli_rows(config, self.home)
        self.assertIn((CLI, "yes", ".vibe/skills"), rows)
        self.assertEqual([row[0] for row in rows], sorted(EXPECTED_CLIS))
        self.assertIn((CLI, "no", ".vibe/skills"), show._cli_rows({**config, "enabled": []}, self.home))
        self.assertRegex(show.build_show(self.home), rf"│ {CLI}\s+│ yes\s+│ \.vibe/skills\s+│")


class MistralVibeCliTests(unittest.TestCase):
    """Level 3: CLI dispatch of `enable`, `disable`, `--set`, and `install` for `mistral-vibe`."""

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.path = self.home / ".config" / "cli-skills" / "config.json"
        for patcher in (
            patch.object(settings, "config_path", side_effect=lambda home=None: self.path),
            patch.object(core, "check_version"),
            patch.object(Path, "home", return_value=self.home),
        ):
            patcher.start()
            self.addCleanup(patcher.stop)

    def run_cli(self, *args: str) -> tuple[int, str, str]:
        """
        @brief Run `core.main` with captured stdout and stderr.
        @param args {tuple[str, ...]} CLI arguments.
        @return {tuple[int, str, str]} Exit code, stdout text, and stderr text.
        """
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = core.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def stored_enabled(self) -> list[str]:
        """@brief Read the `enabled` array persisted in the redirected configuration file."""
        return json.loads(self.path.read_text(encoding="utf-8"))["enabled"]

    def test_enable_and_disable_persist_mistral_vibe(self):
        """
        @brief Verify `enable mistral-vibe` persists the canonical name and `disable mistral-vibe` removes it.
        @expected_output Both commands exit 0 with a confirmation naming `mistral-vibe`; the stored `enabled` array is `["mistral-vibe"]` and then `[]`.
        @satisfies DES-238 REQ-024 REQ-025 REQ-027
        """
        code, out, err = self.run_cli("enable", CLI)
        self.assertEqual((code, err), (0, ""))
        self.assertIn(f"Enabled {CLI}.", out)
        self.assertEqual(self.stored_enabled(), [CLI])
        code, out, err = self.run_cli("disable", CLI)
        self.assertEqual((code, err), (0, ""))
        self.assertIn(CLI, out)
        self.assertEqual(self.stored_enabled(), [])

    def test_unknown_alias_is_rejected(self):
        """
        @brief Verify only the canonical `mistral-vibe` name is accepted by `enable`.
        @expected_output `enable vibe` exits 2 with a stderr diagnostic listing every canonical name; the configuration file is never written.
        @satisfies DES-238 REQ-026
        """
        code, out, err = self.run_cli("enable", "vibe")
        self.assertEqual((code, out), (2, ""))
        self.assertEqual(err, f"Unsupported CLI: vibe. Supported: {', '.join(EXPECTED_CLIS)}.\n")
        self.assertFalse(self.path.exists())

    def test_set_enabled_append_accepts_mistral_vibe(self):
        """
        @brief Verify `--set Global:enabled:+ mistral-vibe` validates and persists the canonical name.
        @expected_output Exit 0 with a `Set Global:enabled` confirmation on stdout and `--get Global:enabled` returning `["mistral-vibe"]`.
        @satisfies DES-238 DES-112 DES-115
        """
        code, out, err = self.run_cli("--set", "Global:enabled:+", CLI)
        self.assertEqual((code, err), (0, ""))
        self.assertTrue(out.startswith("Set Global:enabled"), out)
        self.assertEqual(self.run_cli("--get", "Global:enabled"), (0, '["mistral-vibe"]\n', ""))

    def test_install_places_manifest_skills_in_vibe_home(self):
        """
        @brief Verify `install` with `mistral-vibe` enabled installs every manifest skill under `~/.vibe/skills`.
        @expected_output Exit 0 with one `OK` row per manifest skill for `mistral-vibe`; each packaged `SKILL.md` is installed byte-identically and no `DEBUG.md` is installed.
        @satisfies DES-237 DES-238 REQ-029 REQ-030 REQ-080
        """
        settings.save_config({"enabled": [CLI]}, self.home)
        code, out, err = self.run_cli("install")
        self.assertEqual((code, err), (0, ""))
        entries = build_catalog()["skills"]
        self.assertTrue(entries)
        for entry in entries:
            source = RESOURCES_ROOT / Path(entry["file"]).parent
            destination = self.home / ".vibe" / "skills" / source.name
            with self.subTest(skill=entry["name"]):
                self.assertEqual((destination / "SKILL.md").read_bytes(), (source / "SKILL.md").read_bytes())
                self.assertFalse((destination / "DEBUG.md").exists())
                self.assertRegex(out, rf"│ Skill\s+│ {re.escape(entry['name'])}\s+│ {CLI}\s+│ yes\s+│ OK\s+│")


if __name__ == "__main__":
    unittest.main()
