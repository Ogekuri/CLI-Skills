"""Bundled skill YAML frontmatter contract tests.

@file test_skill_frontmatter.py
@brief Verify bundled `SKILL.md` frontmatter tags, catalog frontmatter validation,
       package-version synchronization, and the `.galias.conf` version rule.
@details HDT static conformance suite. UUTs are the frontmatter parser helpers
         of `src/cli_skills/catalog.py`, the catalog builder frontmatter gate,
         the three bundled `SKILL.md` files, and the `ver_rules` entry of
         `.galias.conf`. The suite asserts YAML-faithful decoding of
         double-quoted scalars and folded `usage: >` blocks, rejection of
         missing or malformed mandatory tags, equality of every skill
         `version` tag with the `cli-skills` package version, and a version
         rule that matches only the frontmatter `version` tag. External
         dependency: deterministic reads of tracked files plus temporary
         directories; no network, clock, randomness, or subprocess is involved.
@satisfies DES-218 DES-219 DES-220 DES-221 DES-222 DES-223 DES-224 DES-236
"""

import json
import tempfile
import unittest
from pathlib import Path

from cli_skills import __version__, catalog
from cli_skills.catalog import (
    REQUIRED_FRONTMATTER_KEYS,
    SEMVER_PATTERN,
    SkillFrontmatterError,
    _parse_frontmatter,
    _unquote_yaml_scalar,
    build_catalog,
    validate_skill_frontmatter,
)

## @brief Repository root resolved relative to this test module.
## @details Keeps the suite independent of the process working directory.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

## @brief Repository-local galias configuration declaring the release version rules.
GALIAS_CONF_PATH = REPOSITORY_ROOT / ".galias.conf"

## @brief Bundled skill directories resolved through the resources package.
BUNDLED_SKILLS = ("eatspot-discovery", "prompt-skill-architect", "pushover-notify")


def make_skill_text(**overrides: str) -> str:
    """
    @brief Build a minimal valid `SKILL.md` text with overridable frontmatter tags.
    @details Emits the five mandatory tags; `name`, `description`,
             `argument-hint`, and `version` are double-quoted scalars and
             `usage` is a folded block. Override values replace the default
             text verbatim.
    @param overrides {str} Tag name to replacement raw value mapping.
    @return {str} Complete `SKILL.md` document text.
    """
    fields = {
        "name": '"demo"',
        "description": '"Demo skill."',
        "argument-hint": '"Run the demo"',
        "version": '"1.2.3"',
        "usage": ">",
    }
    fields.update(overrides)
    lines = ["---"]
    for key in REQUIRED_FRONTMATTER_KEYS:
        lines.append(f"{key}: {fields[key]}")
        if key == "usage" and fields[key] == ">":
            lines.append("  Use the demo when the user asks.")
            lines.append("  Second folded line.")
    lines.append("---")
    lines.append("# demo")
    return "\n".join(lines) + "\n"


class ScalarDecodeTests(unittest.TestCase):
    """Level 0: `_unquote_yaml_scalar` single-line scalar decoding."""

    def test_double_quoted_scalar_unescapes_json_sequences(self):
        """
        @brief Verify double-quoted scalars decode with YAML double-quote semantics.
        @details Decodes escaped quotes, backslashes, and a `\\u00e9` escape and
                 asserts the decoded text matches the expected string.
        @return {None}
        @expected_output `a "quoted" word and é`.
        @satisfies DES-218 DES-221
        """
        raw = '"a \\"quoted\\" word and \\u00e9"'
        self.assertEqual(_unquote_yaml_scalar(raw), 'a "quoted" word and é')

    def test_single_quoted_and_plain_scalars(self):
        """
        @brief Verify single-quoted and plain scalars decode unchanged.
        @details Doubled single quotes become one quote; plain text is verbatim.
        @return {None}
        @expected_output `it's` and `plain text`.
        @satisfies DES-221
        """
        self.assertEqual(_unquote_yaml_scalar("'it''s'"), "it's")
        self.assertEqual(_unquote_yaml_scalar("plain text"), "plain text")


class FrontmatterParseTests(unittest.TestCase):
    """Level 0: `_parse_frontmatter` folded-block and scalar parsing."""

    def test_parses_all_mandatory_tags(self):
        """
        @brief Verify the five mandatory tags parse with folded `usage` content.
        @details Parses the canonical fixture and asserts each tag value; the
                 folded block joins its lines with single spaces and keeps one
                 trailing newline.
        @return {None}
        @expected_output All five tags present with decoded content.
        @satisfies DES-218 DES-219 DES-220 DES-221
        """
        meta = _parse_frontmatter(make_skill_text())
        self.assertEqual(meta["name"], "demo")
        self.assertEqual(meta["description"], "Demo skill.")
        self.assertEqual(meta["argument-hint"], "Run the demo")
        self.assertEqual(meta["version"], "1.2.3")
        self.assertEqual(
            meta["usage"],
            "Use the demo when the user asks. Second folded line.\n",
        )

    def test_folded_block_lines_are_never_parsed_as_keys(self):
        """
        @brief Verify indented block lines containing colons are not keys.
        @details A folded `usage` line shaped like `alpha: not a key` stays
                 inside the block value.
        @return {None}
        @expected_output No `alpha` key; the text appears inside `usage`.
        @satisfies DES-221
        """
        text = make_skill_text()
        text = text.replace(
            "  Use the demo when the user asks.",
            "  alpha: not a key",
        )
        meta = _parse_frontmatter(text)
        self.assertNotIn("alpha", meta)
        self.assertTrue(meta["usage"].startswith("alpha: not a key"))

    def test_missing_or_unterminated_block_returns_empty(self):
        """
        @brief Verify absent or unterminated frontmatter yields an empty mapping.
        @details Parses text without a leading `---` and text without a
                 closing `---`.
        @return {None}
        @expected_output Empty mapping for both inputs.
        @satisfies DES-221
        """
        self.assertEqual(_parse_frontmatter("# no frontmatter\n"), {})
        self.assertEqual(_parse_frontmatter("---\nname: \"x\"\n"), {})

    def test_folded_block_chomping_indicators(self):
        """
        @brief Verify clip, strip, and keep chomping of folded blocks.
        @details Asserts `>` keeps one trailing newline, `>-` strips it, and
                 `>+` keeps every trailing blank line as a newline.
        @return {None}
        @expected_output `a\n`, `a`, and `a\n\n\n` respectively.
        @satisfies DES-220 DES-221
        """
        self.assertEqual(_parse_frontmatter("---\na: >\n  a\n---\n")["a"], "a\n")
        self.assertEqual(_parse_frontmatter("---\na: >-\n  a\n---\n")["a"], "a")
        self.assertEqual(_parse_frontmatter("---\na: >+\n  a\n\n\n---\n")["a"], "a\n\n\n")


class FrontmatterValidationTests(unittest.TestCase):
    """Level 1: `validate_skill_frontmatter` mandatory tag contract gate."""

    def setUp(self):
        """
        @brief Create a temporary directory for synthetic skill paths.
        @details Registers cleanup so no filesystem state leaks between tests.
        @return {None}
        """
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.skill_path = Path(temp.name) / "SKILL.md"

    def validate(self, text: str) -> None:
        """
        @brief Parse and validate one `SKILL.md` text.
        @details Runs `_parse_frontmatter` then `validate_skill_frontmatter`.
        @param text {str} Complete `SKILL.md` text.
        @return {None}
        """
        validate_skill_frontmatter(self.skill_path, _parse_frontmatter(text))

    def test_accepts_complete_frontmatter(self):
        """
        @brief Verify a complete mandatory frontmatter passes validation.
        @details Validates the canonical fixture.
        @return {None}
        @expected_output No exception raised.
        @satisfies DES-222
        """
        self.validate(make_skill_text())

    def test_rejects_each_missing_mandatory_tag(self):
        """
        @brief Verify every mandatory tag is required.
        @details Removes each tag line in turn and expects the tag to be
                 named in the raised diagnostic.
        @return {None}
        @expected_exception SkillFrontmatterError naming the removed tag.
        @satisfies DES-218 DES-219 DES-220 DES-222
        """
        for tag in REQUIRED_FRONTMATTER_KEYS:
            lines = [line for line in make_skill_text().splitlines() if not line.startswith(f"{tag}:")]
            if tag == "usage":
                lines = [line for line in lines if not line.startswith("  ")]
            with self.subTest(tag=tag), self.assertRaises(SkillFrontmatterError) as caught:
                self.validate("\n".join(lines) + "\n")
            self.assertIn(tag, str(caught.exception))

    def test_rejects_blank_and_non_semver_version(self):
        """
        @brief Verify blank tags and non-`x.y.z` versions are rejected.
        @details A blank `argument-hint` and versions `1.2` and `v1.2.3` each
                 raise `SkillFrontmatterError`.
        @return {None}
        @expected_exception SkillFrontmatterError for each invalid input.
        @satisfies DES-219 DES-222
        """
        with self.assertRaises(SkillFrontmatterError):
            self.validate(make_skill_text(**{"argument-hint": '""'}))
        for version in ("1.2", "v1.2.3", "1.2.3-beta"):
            self.assertFalse(SEMVER_PATTERN.fullmatch(version))
            with self.subTest(version=version), self.assertRaises(SkillFrontmatterError):
                self.validate(make_skill_text(version=json.dumps(version)))

    def test_rejects_empty_usage_block(self):
        """
        @brief Verify an empty folded `usage` block is rejected.
        @details Replaces the block content with a single blank line.
        @return {None}
        @expected_exception SkillFrontmatterError naming `usage`.
        @satisfies DES-220 DES-222
        """
        text = make_skill_text().replace("  Use the demo when the user asks.\n  Second folded line.\n", "\n")
        with self.assertRaises(SkillFrontmatterError) as caught:
            self.validate(text)
        self.assertIn("usage", str(caught.exception))


class CatalogFrontmatterGateTests(unittest.TestCase):
    """Level 2: `build_catalog` rejects invalid frontmatter and emits valid skills."""

    def setUp(self):
        """
        @brief Create a resources root with one synthetic skill directory.
        @details Writes `SKILL.md` per test through `write_skill`.
        @return {None}
        """
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.skill_dir = self.root / "skills" / "demo"
        self.skill_dir.mkdir(parents=True)

    def write_skill(self, text: str) -> None:
        """
        @brief Write the synthetic `SKILL.md`.
        @param text {str} Complete `SKILL.md` text.
        @return {None}
        """
        (self.skill_dir / catalog.SKILL_FILE).write_text(text, encoding="utf-8")

    def test_catalog_emits_valid_skill_with_decoded_metadata(self):
        """
        @brief Verify the catalog entry carries decoded frontmatter values.
        @details Builds the catalog from a valid skill and asserts the entry.
        @return {None}
        @expected_output One entry named `demo` with the decoded description.
        @satisfies DES-022 DES-023 DES-024 DES-222
        """
        self.write_skill(make_skill_text())
        entries = build_catalog(self.root)["skills"]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["name"], "demo")
        self.assertEqual(entries[0]["description"], "Demo skill.")
        self.assertEqual(entries[0]["file"], "skills/demo/SKILL.md")

    def test_catalog_rejects_skill_missing_version(self):
        """
        @brief Verify the catalog builder rejects a skill without `version`.
        @details Removes the `version` tag and expects `SkillFrontmatterError`.
        @return {None}
        @expected_exception SkillFrontmatterError.
        @satisfies DES-222
        """
        self.write_skill("\n".join(line for line in make_skill_text().splitlines() if not line.startswith("version:")) + "\n")
        with self.assertRaises(SkillFrontmatterError):
            build_catalog(self.root)


class BundledSkillFrontmatterTests(unittest.TestCase):
    """Level 1: bundled skill frontmatter conformance and version synchronization."""

    def test_bundled_skills_declare_all_mandatory_tags(self):
        """
        @brief Verify every bundled skill declares the five mandatory tags.
        @details Builds the real catalog; a missing tag raises during the
                 build. Additionally asserts each bundled `SKILL.md` declares
                 the tags as double-quoted scalars or a folded `usage: >` block.
        @return {None}
        @expected_output All bundled skills present with all mandatory tags.
        @satisfies DES-218 DES-219 DES-220 DES-222 DES-224 DES-236
        """
        entries = {entry["name"] for entry in build_catalog()["skills"]}
        self.assertTrue(set(BUNDLED_SKILLS) <= entries)
        for name in BUNDLED_SKILLS:
            text = (catalog.RESOURCES_ROOT / "skills" / name / catalog.SKILL_FILE).read_text(encoding="utf-8")
            meta = _parse_frontmatter(text)
            for tag in ("name", "description", "argument-hint", "version"):
                self.assertIn(f'\n{tag}: "', text, f"{name}: {tag} is not a double-quoted scalar")
                self.assertNotIn("\n", meta[tag])
            self.assertIn("\nusage: >\n", text, f"{name}: usage is not a folded block")
            self.assertTrue(meta["usage"].strip())
            self.assertEqual(meta["name"], name)

    def test_bundled_skill_versions_equal_package_version(self):
        """
        @brief Verify every bundled skill `version` tag equals the package version.
        @details Compares each bundled `version` tag with `cli_skills.__version__`.
        @return {None}
        @expected_output Equality for all bundled skills.
        @satisfies DES-219 DES-224 DES-236
        """
        for name in BUNDLED_SKILLS:
            text = (catalog.RESOURCES_ROOT / "skills" / name / catalog.SKILL_FILE).read_text(encoding="utf-8")
            self.assertEqual(_parse_frontmatter(text)["version"], __version__, name)

    def test_galias_version_rule_targets_frontmatter_version_only(self):
        """
        @brief Verify `.galias.conf` declares a `SKILL.md` version rule.
        @details Parses `.galias.conf`, selects the `ver_rules` entry whose
                 pattern is `src/resources/skills/**/SKILL.md`, and applies its
                 regex with the same group-1 extraction used by `galias`. The
                 rule must match exactly once per bundled skill with the package
                 version and must not match the skill body text.
        @return {None}
        @expected_output One match per bundled `SKILL.md` equal to the package
                 version; zero matches on the frontmatter-stripped body.
        @satisfies DES-223 DES-224 DES-236
        """
        import re

        rules = json.loads(GALIAS_CONF_PATH.read_text(encoding="utf-8"))["ver_rules"]
        patterns = [rule["pattern"] for rule in rules]
        self.assertIn("src/resources/skills/**/SKILL.md", patterns)
        regex = re.compile(next(rule["regex"] for rule in rules if rule["pattern"] == "src/resources/skills/**/SKILL.md"))
        for name in BUNDLED_SKILLS:
            text = (catalog.RESOURCES_ROOT / "skills" / name / catalog.SKILL_FILE).read_text(encoding="utf-8")
            found = [match.group(1) for match in regex.finditer(text)]
            self.assertEqual(found, [__version__], name)
            body = text.split("---\n", 2)[2]
            self.assertEqual(regex.findall(body), [], name)


if __name__ == "__main__":
    unittest.main()
