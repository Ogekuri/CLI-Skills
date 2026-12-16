"""Bundled `eatspot-discovery` skill contract, manifest, and lifecycle tests.

@file test_eatspot_skill.py
@brief Verify packaging, frontmatter, manifest synchronization, `mcp-google-api`
       v0.30.0/v0.31.0 interface compatibility, unchanged place-discovery
       invariants, and install/show/uninstall lifecycle for `eatspot-discovery`.
@details HDT static and local-filesystem conformance suite. Validates layout,
         non-empty `DEBUG.md` overlay, mandatory YAML frontmatter tags,
         description length bound, `.galias.conf` version rule match,
         `manifest.json` equality with `catalog.build_catalog()`, all 21
         `mcp-google-api` tools in the Tool Coverage Map, accurate transformed
         payload fields and REST pagination semantics, absence of stale tokens,
         unchanged place-discovery thresholds and Osteria Veglio regression
         rules, and isolated install/show/uninstall in plain and
         `--enable-skills-debug` modes inside ephemeral temporary directories.
@satisfies DES-021 DES-022 DES-023 DES-024 DES-203 DES-205 DES-206 DES-207 DES-208 DES-209 DES-210 DES-211 DES-212 DES-213 DES-214 DES-215 DES-216 DES-217 DES-218 DES-219 DES-220 DES-222 DES-223 DES-224 REQ-078 REQ-080 REQ-081 REQ-082
"""

from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path

from cli_skills import __version__, installer, settings, show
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
SKILL_NAME = "eatspot-discovery"

## @brief Repository root resolved relative to this test module.
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]

## @brief Packaged directory of the bundled `eatspot-discovery` skill.
SKILL_DIR = RESOURCES_ROOT / "skills" / SKILL_NAME

## @brief Packaged `SKILL.md` path for `eatspot-discovery`.
SKILL_PATH = SKILL_DIR / SKILL_FILE

## @brief Packaged `DEBUG.md` overlay path for `eatspot-discovery`.
DEBUG_PATH = SKILL_DIR / DEBUG_FILE

## @brief Maximum portable Agent Skills description length in characters.
MAX_DESCRIPTION_LENGTH = 1024

## @brief Complete canonical set of all 21 `mcp-google-api` v0.31.0 MCP tools.
EXPECTED_MCP_GOOGLE_API_TOOLS = (
    "maps_search_places",
    "maps_place_details",
    "maps_search_nearby",
    "maps_explore_area",
    "maps_compare_places",
    "maps_geocode",
    "maps_reverse_geocode",
    "maps_batch_geocode",
    "maps_plan_route",
    "maps_directions",
    "maps_distance_matrix",
    "maps_search_along_route",
    "maps_local_rank_tracker",
    "maps_weather",
    "maps_air_quality",
    "maps_timezone",
    "maps_elevation",
    "maps_static_map",
    "maps_autocomplete",
    "maps_validate_address",
    "maps_area_insights",
)


class EatspotSkillPackagingTests(unittest.TestCase):
    """Level 1: layout, frontmatter, `.galias.conf` version sync, and manifest."""

    def test_layout_and_nonempty_debug_overlay(self):
        """
        @brief Verify `eatspot-discovery` directory layout and non-empty `DEBUG.md`.
        @details Validates canonical layout with `validate_skill_layout` and
                 asserts `SKILL.md` exists alongside a non-empty `DEBUG.md`.
        @return {None}
        @expected_output Layout validation passes and `DEBUG.md` contains the
                 `PART II — DEBUG` overlay.
        @satisfies DES-203 DES-216
        """
        self.assertTrue(SKILL_DIR.is_dir())
        self.assertTrue(SKILL_PATH.is_file())
        self.assertTrue(DEBUG_PATH.is_file())
        self.assertIsNone(validate_skill_layout(SKILL_DIR))
        overlay = DEBUG_PATH.read_text(encoding="utf-8")
        self.assertIn("PART II — DEBUG", overlay)

    def test_frontmatter_contract_and_version_sync(self):
        """
        @brief Verify `eatspot-discovery` YAML frontmatter tags, 21-tool count, and version sync.
        @details Parses and validates frontmatter, checks exact `name`, semver
                 `version == __version__`, `21 tools` declaration without stale
                 `18 tools`, description length `<= 1024`, folded `usage: >`,
                 and strict single frontmatter match for `.galias.conf`.
        @return {None}
        @expected_output All frontmatter, 21-tool, and version-rule assertions pass.
        @satisfies DES-205 DES-218 DES-219 DES-220 DES-222 DES-223 DES-224
        """
        text = SKILL_PATH.read_text(encoding="utf-8")
        meta = _parse_frontmatter(text)
        validate_skill_frontmatter(SKILL_PATH, meta)
        self.assertEqual(meta["name"], SKILL_NAME)
        self.assertEqual(meta["version"], __version__)
        self.assertLessEqual(len(meta["description"]), MAX_DESCRIPTION_LENGTH)
        self.assertIn("21 tools", meta["description"])
        self.assertNotIn("18 tools", meta["description"])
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
        @brief Verify `manifest.json` equals `build_catalog()` and lists 21 tools for `eatspot-discovery`.
        @details Compares tracked `src/resources/manifest.json` against the
                 generated catalog and checks exact `file`, `name`, and
                 `description` parity with `SKILL.md` frontmatter.
        @return {None}
        @expected_output Exact manifest parity with `eatspot-discovery` entry
                 declaring `21 tools`.
        @satisfies DES-021 DES-022 DES-023 DES-024 DES-205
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
        self.assertIn("21 tools", matching[0]["description"])
        self.assertNotIn("18 tools", matching[0]["description"])


class EatspotMcpCompatibilityTests(unittest.TestCase):
    """Level 1: `mcp-google-api` v0.30.0/v0.31.0 interface compatibility invariants."""

    @classmethod
    def setUpClass(cls):
        """
        @brief Load packaged `SKILL.md` and `DEBUG.md` text once for contract checks.
        @details Reads tracked files read-only without mutating repository state.
        @return {None}
        """
        cls.skill_text = SKILL_PATH.read_text(encoding="utf-8")
        cls.skill_body = cls.skill_text.split("---\n", 2)[2]
        cls.debug_text = DEBUG_PATH.read_text(encoding="utf-8")

    def test_tool_coverage_map_lists_all_21_mcp_google_api_tools(self):
        """
        @brief Verify Section 3 Tool Coverage Map declares exactly all 21 tools.
        @details Extracts every tool row from Section 3 and checks exact count
                 and identity against `EXPECTED_MCP_GOOGLE_API_TOOLS`, plus
                 auxiliary-only guidance for the three v0.31.0 tools.
        @return {None}
        @expected_output Section 3 heading and table match all 21 tool names.
        @satisfies DES-205
        """
        self.assertIn("### 3. Tool Coverage Map — all 21 mcp-google-api tools", self.skill_body)
        section = self.skill_body.split("### 3. Tool Coverage Map", 1)[1].split("### 4. Maximum Budget", 1)[0]
        tools = re.findall(r"^\|\s*`(maps_[a-z_]+)`\s*\|", section, flags=re.MULTILINE)
        self.assertEqual(len(tools), 21)
        self.assertEqual(tuple(tools), EXPECTED_MCP_GOOGLE_API_TOOLS)
        for aux_tool in ("maps_autocomplete", "maps_validate_address", "maps_area_insights"):
            row = next(line for line in section.splitlines() if f"`{aux_tool}`" in line)
            self.assertIn("never replaces discovery or validation", row)

    def test_no_stale_tool_count_flag_field_or_sdk_caveat_remains(self):
        """
        @brief Verify obsolete tokens are absent from `SKILL.md` and `DEBUG.md`.
        @details Asserts removal of `18 tools`, `all 18`, `--debug-skills`,
                 `geometry.location`, false SDK pagination caveat, and bare
                 `user_ratings_total` API field name while keeping
                 `user_ratings_total_interpreted` in `DEBUG.md`.
        @return {None}
        @expected_output Zero stale tokens in both skill documents.
        @satisfies DES-205 DES-214 DES-216 REQ-078 REQ-080 REQ-081
        """
        combined = self.skill_text + "\n" + self.debug_text
        for stale in (
            "18 tools",
            "all 18",
            "--debug-skills",
            "mcp-google-api install",
            "geometry.location",
            "underlying SDK has no server-side effect",
        ):
            self.assertNotIn(stale, combined, f"Found stale token: {stale!r}")
        self.assertIsNone(re.search(r"\buser_ratings_total\b", self.skill_text))
        self.assertIsNone(re.search(r"\buser_ratings_total\b", self.debug_text))
        self.assertIn("user_ratings_total_interpreted", self.debug_text)

    def test_interface_payload_fields_rest_pagination_and_envelopes_accurate(self):
        """
        @brief Verify transformed payload fields, REST pagination, and envelope rules.
        @details Asserts accurate `total_ratings`, `raw_response`, `raw_place`,
                 `address`, `location` (`{ lat, lng }`), `open_now` vs
                 `opening_hours.open_now`, `raw_place.regularOpeningHours`,
                 `places:searchText` pagination, `locationRestriction` mutual
                 exclusion with `locationBias`, comma-separated `field_mask`,
                 top-level envelope prohibition with `maps_batch_geocode`
                 `results[]` exception, and `--enable-skills-debug` references.
        @return {None}
        @expected_output All `mcp-google-api` v0.31.0 interface clauses present.
        @satisfies DES-205 DES-214 DES-216 REQ-078 REQ-081
        """
        for expected in (
            "--enable-skills-debug",
            "`total_ratings`",
            "`userRatingCount`",
            "`raw_response`",
            "`raw_place`",
            "`location` (`{ lat, lng }`)",
            "`open_now` (on `maps_search_places`)",
            "`opening_hours.open_now` (on `maps_place_details`)",
            "`raw_place.regularOpeningHours`",
            "`places:searchText`",
            "`locationRestriction`",
            "mutually exclusive with `locationBias`",
            "comma-separated string",
            "`maps_batch_geocode`",
            "{ address, success, data | error }",
            "nextPageToken?, field_mask, raw_response?",
        ):
            self.assertIn(expected, self.skill_body, f"Missing in SKILL.md: {expected!r}")

        for expected in (
            "cli-skills install --enable-skills-debug",
            "comma-separated string",
            "`raw_response`/`raw_place`",
            "`total_ratings`",
            "`raw_place.userRatingCount`",
        ):
            self.assertIn(expected, self.debug_text, f"Missing in DEBUG.md: {expected!r}")


class EatspotDiscoveryLogicInvariantsTests(unittest.TestCase):
    """Level 1: unchanged place-discovery rules and output structure (`DES-206`..`DES-216`)."""

    @classmethod
    def setUpClass(cls):
        """
        @brief Load packaged `SKILL.md` and `DEBUG.md` text for discovery-invariant checks.
        @details Reads tracked files read-only.
        @return {None}
        """
        cls.skill_body = SKILL_PATH.read_text(encoding="utf-8").split("---\n", 2)[2]
        cls.debug_text = DEBUG_PATH.read_text(encoding="utf-8")

    def test_api_verification_and_operating_modes_preserved(self):
        """
        @brief Verify `API_VERIFIED`, `MCP_SERVER_UNAVAILABLE`, and no-fallback rules.
        @details Confirms top-priority integrity rule and strict two-mode model.
        @return {None}
        @expected_output Both operating modes and anti-fabrication prohibition present.
        @satisfies DES-206 DES-207
        """
        for clause in (
            "MODE `API_VERIFIED`",
            "MODE `MCP_SERVER_UNAVAILABLE`",
            "There is NO fallback mode",
            "MUST NEVER invent, reconstruct, or simulate data",
        ):
            self.assertIn(clause, self.skill_body)

    def test_budget_price_levels_and_money_rules_preserved(self):
        """
        @brief Verify default budgets, cumulative `priceLevels`, and Money formula.
        @details Checks EUR 10/30/40 defaults, 4 budget tiers, `MAX_PRICE <= BUDGET_MAX`,
                 and `AMOUNT = Number(units) + nanos / 1000000000`.
        @return {None}
        @expected_output Every economic filter threshold and formula matches `DES-208`.
        @satisfies DES-208
        """
        for clause in (
            "breakfast EUR 10, lunch EUR 30, dinner EUR 40",
            "| 10–29 EUR | `PRICE_LEVEL_INEXPENSIVE` |",
            "| 30–49 EUR | `PRICE_LEVEL_MODERATE` |",
            "| 50–69 EUR | `PRICE_LEVEL_EXPENSIVE` |",
            "| 70 EUR or more | `PRICE_LEVEL_VERY_EXPENSIVE` |",
            "MAX_PRICE <= BUDGET_MAX",
            "AMOUNT = Number(units) + nanos / 1000000000",
        ):
            self.assertIn(clause, self.skill_body)

    def test_quality_grades_categories_hours_and_distance_preserved(self):
        """
        @brief Verify Grade A-E thresholds, category mapping, meal windows, and radii.
        @details Checks all five grade rows, `minRating` mapping, core venue types,
                 breakfast/lunch/dinner windows, and 3/10/20 km limits.
        @return {None}
        @expected_output All thresholds and rules match `DES-209`..`DES-212`.
        @satisfies DES-209 DES-210 DES-211 DES-212
        """
        for clause in (
            "| A | 4.5 | 500 |",
            "| B | 4.5 | 300 |",
            "| C | 4.3 | 300 |",
            "| D | 4.3 | 100 |",
            "| E | 4.1 | 100 |",
            "Grade A → `minRating: 4.5`; Grade B → `4.5`; Grade C → `4.0`; Grade D → `4.0`; Grade E → `4.0`",
            "| `restaurant` | Restaurant |",
            "| `cafe` | Cafe |",
            "| `bar` | Bar |",
            "| `bakery` | Bakery / Pastry shop |",
            "| `meal_takeaway` | Takeaway |",
            "breakfast 07:00–11:00, lunch 12:00–15:00, dinner 19:00–23:00",
            "Mode A: city center / on foot — max 3 km.",
            "Mode B: nearby / car / motorcycle — max 10 km.",
            "Mode C: extended area — max 20 km.",
        ):
            self.assertIn(clause, self.skill_body)

    def test_progressive_search_regression_case_output_and_debug_preserved(self):
        """
        @brief Verify Grade A-E progression, Osteria Veglio case, A/B/C output, and DEBUG JSON.
        @details Confirms progressive search rules, raw-payload immutability,
                 Osteria Veglio regression case, Standard Output sections A/B/C,
                 and parseable JSON diagnostic schema in `DEBUG.md` Section D4.
        @return {None}
        @expected_output Progressive search, regression case, output structure,
                 and DEBUG JSON schema satisfy `DES-213`..`DES-216`.
        @satisfies DES-213 DES-214 DES-215 DES-216
        """
        for clause in (
            "Progression: A → B → C → D → E.",
            "at least five fully validated results",
            "Deduplicate results by `place_id`.",
            "ChIJY2oWYByu0hIRZXOOaToUTA8",
            "final outcome EXCLUDED",
            "A. Search summary",
            "B. Validated venues",
            "C. Notes and limitations",
            "when that overlay is absent, emit no debug section.",
        ):
            self.assertIn(clause, self.skill_body)

        match = re.search(r"```json\n(\[.*?\])\n```", self.debug_text, flags=re.DOTALL)
        if match is None:
            self.fail("Missing JSON diagnostic schema block in DEBUG.md")
        schema = json.loads(match.group(1))
        self.assertIsInstance(schema, list)
        self.assertEqual(schema[0]["tool"], "maps_search_places")


class EatspotSkillLifecycleTests(unittest.TestCase):
    """Level 2: isolated plain and `--enable-skills-debug` install lifecycle."""

    def setUp(self):
        """
        @brief Create an ephemeral home directory for isolated install checks.
        @details Registers cleanup so tests never touch user or repository files.
        @return {None}
        """
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.target = PiTarget()
        self.catalog = build_catalog()
        self.destination = self.target.skills_dir(self.home) / SKILL_NAME

    def test_plain_and_debug_overlay_install_and_uninstall(self):
        """
        @brief Verify plain install omits DEBUG overlay and debug install appends it.
        @details Installs `eatspot-discovery` with `debug_overlay=False`, verifies
                 absence of `PART II — DEBUG` and destination `DEBUG.md`, then
                 reinstalls with `debug_overlay=True`, verifies exact equality
                 with `debug_overlay_bytes(SKILL_DIR)` and `show` status `OK`,
                 and uninstalls cleanly.
        @return {None}
        @expected_output Both install modes report `OK` and uninstall removes
                 the skill directory cleanly.
        @satisfies DES-203 DES-216 DES-217 REQ-080 REQ-081 REQ-082
        """
        settings.save_config({"enabled": ["pi"]}, home=self.home)

        installer.install_target(self.target, self.catalog, home=self.home, debug_overlay=False)
        plain_installed = (self.destination / SKILL_FILE).read_text(encoding="utf-8")
        self.assertNotIn("PART II — DEBUG", plain_installed)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_OK)

        installer.install_target(self.target, self.catalog, home=self.home, debug_overlay=True)
        debug_installed_bytes = (self.destination / SKILL_FILE).read_bytes()
        self.assertEqual(debug_installed_bytes, debug_overlay_bytes(SKILL_DIR))
        self.assertIn(b"PART II \xe2\x80\x94 DEBUG", debug_installed_bytes)
        self.assertFalse((self.destination / DEBUG_FILE).exists())
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_OK)

        report = show.build_show(home=self.home)
        self.assertIn(SKILL_NAME, report)
        self.assertIn(STATUS_OK, report)

        installer.uninstall_target(self.target, self.catalog, home=self.home)
        self.assertFalse(self.destination.exists())
        self.assertEqual(_skill_status(SKILL_DIR, self.destination), STATUS_MISSING)


if __name__ == "__main__":
    unittest.main()
