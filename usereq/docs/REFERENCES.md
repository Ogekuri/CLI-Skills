# Files Structure
```
.
└── src
    ├── cli_skills
    │   ├── __init__.py
    │   ├── __main__.py
    │   ├── catalog.py
    │   ├── configops.py
    │   ├── configview.py
    │   ├── core.py
    │   ├── installer.py
    │   ├── pushover.py
    │   ├── render.py
    │   ├── schema.py
    │   ├── settings.py
    │   ├── show.py
    │   └── targets.py
    └── resources
        └── __init__.py
```

## `src/cli_skills/__init__.py` (Python, 13L, 0 symbols)
> Imports: `.core import main`

## `src/cli_skills/__main__.py` (Python, 11L, 0 symbols)
> Imports: `sys`, `.core import main`

## `src/cli_skills/catalog.py` (Python, 376L, 21 symbols)
> Generate the skills manifest for `src/resources`.
> Satisfies: DES-018, DES-019, DES-021, DES-022, DES-023, DES-024, DES-067, DES-068, DES-069, DES-070, DES-071, DES-072, DES-073, DES-203, DES-204, DES-217, DES-218, DES-219, DES-220, DES-221, DES-222
> Imports: `__future__ import annotations`, `importlib.resources as ires`, `json`, `re`, `pathlib import Path`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`RESOURCES_ROOT`|var|pub|25|Bundled resources root resolved through the `cli_skills.resources` package.|DES-020, DES-157|
|`MANIFEST_PATH`|var|pub|26|||
|`SKILL_FILE`|var|pub|29|Canonical name of the skill definition file at the skill root.|DES-067|
|`DEBUG_FILE`|var|pub|32|Canonical name of the debug overlay file at the skill root.|DES-203, REQ-080, REQ-081|
|`SKILL_SUPPORT_DIRECTORIES`|var|pub|35|Canonical skill support subdirectory names allowed at the skill root.||
|`REFERENCE_SUPPORT_DIRECTORIES`|var|pub|38|Canonical nested subdirectory names allowed directly under `references`.||
|`REQUIRED_FRONTMATTER_KEYS`|var|pub|41|Mandatory YAML frontmatter tag names required in every bundled `SKILL.md`.|DES-018, DES-019, DES-218, DES-219, DES-220, DES-222|
|`BLOCK_SCALAR_INDICATORS`|var|pub|50|Supported YAML block-scalar header indicators handled by `_parse_frontmatter`.|DES-221|
|`SEMVER_PATTERN`|var|pub|53|Semantic version pattern `x.y.z` required for the frontmatter `version` tag.|DES-219, DES-222|
|`SkillLayoutError`|class|pub|56-65|Signal a bundled skill layout that violates the canonical support layout.|DES-073|
|`SkillFrontmatterError`|class|pub|66-76|Signal a bundled skill `SKILL.md` frontmatter contract violation.|DES-018, DES-019, DES-218, DES-219, DES-220, DES-222|
|`validate_skill_layout`|fn|pub|77-105|Validate a bundled skill directory against the canonical support layout.|DES-067, DES-068, DES-069, DES-070, DES-071, DES-072, DES-073, DES-203|
|`debug_overlay_bytes`|fn|pub|106-128|Build the canonical debug-appended `SKILL.md` bytes for one skill.|DES-217, REQ-081, REQ-082|
|`_unquote_yaml_scalar`|fn|priv|129-151|Decode a single-line YAML scalar value into plain text.|DES-221|
|`_decode_block_scalar`|fn|priv|152-190|Decode indented YAML block-scalar lines into normalized text.|DES-220, DES-221|
|`_fold_block`|fn|priv|191-228|Fold dedented block-scalar content lines per YAML folded style.|DES-220, DES-221|
|`_parse_frontmatter`|fn|priv|229-279|Parse top-level key/value fields from a YAML frontmatter block.|DES-018, DES-019, DES-218, DES-219, DES-220, DES-221|
|`validate_skill_frontmatter`|fn|pub|280-311|Validate parsed frontmatter metadata for one bundled `SKILL.md`.|DES-018, DES-019, DES-218, DES-219, DES-220, DES-222|
|`_discover_skills`|fn|priv|312-324|Discover `SKILL.md` files under `root/skills`.||
|`build_catalog`|fn|pub|325-326|||
|`write_catalog`|fn|pub|357-359|Build the skills catalog dictionary.|DES-018, DES-019, DES-021, DES-022, DES-023, DES-024, DES-067, DES-068, DES-069, DES-070, DES-071, DES-072, DES-073, DES-218, DES-219, DES-220, DES-221, DES-222|

## `src/cli_skills/configops.py` (Python, 308L, 13 symbols)
> Validated, atomic configuration reads and mutations over the canonical schema.
> Satisfies: DES-104, DES-109, DES-111, DES-112, DES-113, DES-114, DES-134, DES-135
> Imports: `__future__ import annotations`, `copy`, `json`, `pathlib import Path`, `typing import Any`, `. import schema, settings`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`ConfigError`|class|pub|24-32|Signal a configuration read, resolution, or persistence failure.|DES-109, DES-114, DES-117|
|`ensure_initialized`|fn|pub|33-51|Create the configuration directory and file from schema defaults.|DES-111|
|`read_config`|fn|pub|52-65|Read the configuration with normalized defaults for display commands.|DES-111, DES-115, DES-132|
|`read_raw`|fn|pub|66-78|Read the unmodified on-disk configuration bytes.|DES-111, DES-116|
|`read_strict`|fn|pub|79-99|Read and strictly validate the configuration before a mutation.|DES-112, DES-114|
|`get_value`|fn|pub|100-113|Read the value addressed by a resolved path.|DES-109, DES-110, DES-115, DES-134|
|`apply_set`|fn|pub|114-156|Apply one `--set` operation and return a new configuration object.|DES-110, DES-112, DES-129, DES-134, DES-135|
|`apply_unset`|fn|pub|157-191|Apply one `--unset` operation and return a new configuration object.|DES-114, DES-128, DES-134, DES-135|
|`set_path`|fn|pub|192-216|Resolve one `--set` path, validate the result, and persist atomically.|DES-111, DES-112, DES-113, DES-114|
|`unset_path`|fn|pub|217-240|Resolve one `--unset` path, validate the result, and persist atomically.|DES-111, DES-113, DES-114, DES-128|
|`_parse`|fn|priv|241-256|Resolve a canonical path and normalize schema errors.|DES-109, DES-117|
|`_navigate`|fn|priv|257-285|Walk resolved path steps over the configuration object.|DES-109, DES-110, DES-134|
|`_check_index`|fn|priv|286-308|Validate one array index against the current array length.|DES-134|

## `src/cli_skills/configview.py` (Python, 345L, 19 symbols)
> Build `--print` and `--info` node trees from the canonical schema.
> Satisfies: DES-118, DES-119, DES-121, DES-122, DES-123, DES-124, DES-125, DES-126, DES-129, DES-133
> Imports: `__future__ import annotations`, `json`, `shlex`, `typing import Any`, `. import configops, schema`, `.render import Node, render_table, render_tree`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PRINT_ROOT`|var|pub|21|Heading of the `--print` display root.||
|`INFO_ROOT`|var|pub|23|Heading of the `--info` display root.||
|`render_print`|fn|pub|33-47|Headers of the allowed-values table rendered by `--info`.|DES-118, DES-122, DES-123, DES-127|
|`build_print`|fn|pub|48-68|Build the `--print` node tree for the whole configuration or one subtree.|DES-118, DES-122, DES-127|
|`render_info`|fn|pub|69-81|Render the `--info` tree for the whole schema or one subtree.|DES-118, DES-125, DES-126, DES-127|
|`build_info`|fn|pub|82-100|Build the `--info` node tree for the whole schema or one subtree.|DES-118, DES-125, DES-126, DES-127|
|`_print_section`|fn|priv|101-124|Build one `--print` section node with its real children.|DES-119, DES-126, DES-127|
|`_print_child`|fn|priv|125-138|Build one `--print` child node, dispatching sections and parameters.|DES-122, DES-123, DES-124|
|`_print_leaf`|fn|priv|139-165|Build one `--print` parameter node with its attached detail lines.|DES-121, DES-122, DES-123, DES-124|
|`_print_array`|fn|priv|166-189|Build one `--print` array parameter node.|DES-121, DES-123|
|`_info_section`|fn|priv|190-205|Build one `--info` section node with its real children.|DES-125, DES-126|
|`_info_child`|fn|priv|206-218|Build one `--info` child node, dispatching sections and parameters.|DES-125|
|`_info_leaf`|fn|priv|219-261|Build one `--info` parameter node with attached schema details.|DES-125, DES-128, DES-129|
|`_selection_rows`|fn|priv|262-277|Build `Sel \| Value` rows with exactly one active selection row.|DES-124|
|`_allowed_rows`|fn|priv|278-294|Build `Value \| Default \| Meaning` rows for one selection node.|DES-125|
|`_type_text`|fn|priv|295-306|Format the bracketed schema type and constraint text of one node.|DES-125|
|`_argument`|fn|priv|307-322|Format one command-line argument as a shell-safe literal.|DES-129|
|`_json`|fn|priv|323-334|Encode one value as a single-line JSON literal.|DES-122, DES-132|
|`_require_item`|fn|priv|335-345|Return the declared item schema of an array node.|DES-123|

## `src/cli_skills/core.py` (Python, 762L, 36 symbols)
> Imports: `__future__ import annotations`, `json`, `re`, `subprocess  # nosec B404`, `sys`, `time`, `datetime import UTC, datetime`, `pathlib import Path`, `urllib.error import HTTPError`, `urllib.request import Request, urlopen`, `. import __version__, configops, configview, pushover, sc...`, `.installer import install_status_rows, uninstall_enabled`, `.render import render_table`, `.settings import load_config, save_config`, `.show import build_show`, `.targets import TARGETS, resolve_target`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PYPI_ENDPOINT`|var|pub|24|PyPI JSON API endpoint for the newest published version.|REQ-002|
|`ENDPOINT`|var|pub|25|||
|`INSTALL_STATUS_HEADERS`|var|pub|30|Column headers of the `install` installation summary table.|DES-200|
|`UPGRADE`|var|pub|39|Standard upgrade argv upgrading to the newest PyPI release without force.|REQ-010|
|`UPGRADE_FORCE`|var|pub|44|Forced-upgrade argv forcing download and complete reinstallation from PyPI.|DES-103, REQ-067|
|`GITHUB_GIT_URL`|var|pub|49|Git source of the GitHub release upgrade.|DES-082, REQ-063|
|`_develop_argv`|fn|priv|52-69|Build the GitHub upgrade argv, optionally pinned to one release tag.|DES-082, DES-103, REQ-063, REQ-067, REQ-068|
|`UPGRADE_DEVELOP`|var|pub|74|Upgrade command argv installing the latest tagged GitHub release via git.|REQ-063|
|`UPGRADE_DEVELOP_FORCE`|var|pub|79|Forced-upgrade argv forcing download and complete reinstallation from GitHub.|DES-103, REQ-068|
|`UNINSTALL`|var|pub|80|||
|`SKILLS_INSTALL`|var|pub|81|||
|`CONFIG_COMMANDS`|var|pub|131|Configuration commands dispatched through the shared schema.|DES-105, DES-106, DES-130|
|`cache_path`|fn|pub|134-137|||
|`_human`|fn|priv|138-141|||
|`_version`|fn|priv|142-148|||
|`_http_json`|fn|priv|149-166|Perform one HTTP GET and parse the JSON response body.|CTN-006, REQ-002, REQ-061|
|`fetch_pypi_latest`|fn|pub|167-184|Fetch the newest published version from the PyPI JSON API.|REQ-002, REQ-003, REQ-059|
|`_github_tag`|fn|priv|185-202|Fetch the raw `tag_name` of the newest GitHub release.|REQ-061, REQ-062|
|`fetch_github_latest`|fn|pub|203-223|Fetch the newest GitHub release version in `x.y.z` form.|REQ-061, REQ-062, REQ-063|
|`_failure_reason`|fn|priv|224-247|Normalize one release-fetch failure to a concise reason string.|REQ-066|
|`_latest_release_ref`|fn|priv|248-268|Resolve the git revision of the latest GitHub release.|DES-082, REQ-062, REQ-066|
|`_report_line`|fn|priv|269-283|Format one aligned `--ver`/`--version` report line.|REQ-006, REQ-060, REQ-061, REQ-070|
|`check_version`|fn|pub|284-345|Run the cached automatic release check against PyPI.|REQ-001, REQ-002, REQ-003, REQ-004, REQ-005, REQ-016, REQ-017, REQ-018, REQ-019, REQ-020, REQ-021, REQ-022, REQ-023, REQ-059, REQ-077, CTN-006, CTN-007, CTN-008, DES-009, DES-010, DES-011, DES-012, DES-013|
|`_manage`|fn|priv|346-356|||
|`_post_upgrade_install`|fn|priv|357-381|Install bundled resources through `cli-skills install` after a successful upgrade.|REQ-043, REQ-044, REQ-046, REQ-058|
|`_run_upgrade`|fn|priv|382-402|Execute one upgrade command and chain the post-upgrade install.|REQ-010, REQ-011, REQ-012, REQ-043, REQ-044, REQ-045, REQ-046, REQ-063, REQ-067, REQ-068, REQ-069|
|`_unsupported`|fn|priv|403-414|Build an unsupported-CLI diagnostic message.|REQ-026, DES-092|
|`_enable`|fn|priv|415-440|Enable resource installation for one supported CLI.|REQ-024, REQ-026, REQ-027, REQ-028, DES-131|
|`_disable`|fn|priv|441-467|Disable resource installation for one supported CLI.|REQ-025, REQ-026, REQ-027, REQ-028, DES-131|
|`_install`|fn|priv|468-495|Install bundled resources for all enabled CLIs.|REQ-029, REQ-030, REQ-031, REQ-032, REQ-057, REQ-080, REQ-081, DES-200|
|`_uninstall`|fn|priv|496-517|Remove installed bundled resources for all enabled CLIs.|REQ-047, REQ-054, REQ-055, REQ-056|
|`_show`|fn|priv|518-530|Print packaged resources, CLI configuration, and installation status.|REQ-037, REQ-038, REQ-039, REQ-042|
|`_upgrade_command`|fn|priv|531-558|Resolve the upgrade argv for the options following `--upgrade`.|DES-082, DES-103, REQ-010, REQ-063, REQ-067, REQ-068|
|`_configure`|fn|priv|559-621|Execute one configuration display or mutation command.|DES-105, DES-106, DES-111, DES-115, DES-116, DES-117, DES-130|
|`_pushover`|fn|priv|622-651|Dispatch the `pushover` notification command.|REQ-083, REQ-085, REQ-086, REQ-087, REQ-088, REQ-089|
|`main`|fn|pub|652-762|Run the automatic release check and dispatch one CLI command.|REQ-006, REQ-007, REQ-008, REQ-009, REQ-010, REQ-011, REQ-012, REQ-013, REQ-014, REQ-015, REQ-024, REQ-025, REQ-026, REQ-029, REQ-030, REQ-031, REQ-032, REQ-034, REQ-037, REQ-042, REQ-043, REQ-044, REQ-045, REQ-046, REQ-047, REQ-054, REQ-055, REQ-056, REQ-057, REQ-058, REQ-059, REQ-060, REQ-061, REQ-062, REQ-063, REQ-064, REQ-065, REQ-066, REQ-067, REQ-068, REQ-069, REQ-070, REQ-071, REQ-078, REQ-079, REQ-080, REQ-081, REQ-083, REQ-084, REQ-085, REQ-086, REQ-087, REQ-088, REQ-089, DES-089, DES-103, DES-105, DES-106, DES-130|

## `src/cli_skills/installer.py` (Python, 240L, 8 symbols)
> Orchestrate skill installation for enabled CLI targets.
> Satisfies: PRJ-009, PRJ-011, REQ-029, REQ-030, REQ-032, REQ-035, REQ-047, REQ-048, REQ-051, REQ-052, REQ-053, REQ-056, REQ-080, REQ-081, DES-055, DES-062, DES-064, DES-073, DES-222
> Imports: `__future__ import annotations`, `collections.abc import Iterable`, `dataclasses import dataclass`, `pathlib import Path`, `.catalog import (`, `.settings import load_config`, `.targets import CliTarget, resolve_target`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`InstallError`|class|pub|28-36|Signal a manifest or packaged-resource installation failure.|REQ-035|
|`InstallSummary`|class|pub|38-53|Summarize one CLI installation result.|REQ-029|
|`UninstallSummary`|class|pub|55-68|Summarize one CLI uninstallation result.|REQ-054|
|`_skill_directories`|fn|priv|69-71|||
|`install_target`|fn|pub|99-104|Resolve manifest skill entries to packaged skill directories.|DES-055, DES-062, REQ-035|
|`install_status_rows`|fn|pub|131-133|Install manifest skills for one CLI target.|REQ-029, REQ-080, REQ-081, DES-055, DES-056, DES-057, DES-062|
|`uninstall_target`|fn|pub|180-184|Install bundled resources for every enabled CLI and build outcome rows.|REQ-029, REQ-030, REQ-031, REQ-032, REQ-057, REQ-080, REQ-081, DES-064, DES-073, DES-222|
|`uninstall_enabled`|fn|pub|209-210|Remove manifest skills for one CLI target.|REQ-047, REQ-048, REQ-051, REQ-052|

## `src/cli_skills/pushover.py` (Python, 371L, 21 symbols)
> Standard-library Pushover Message API client and local request validation.
> Satisfies: DES-228, DES-229, REQ-083, REQ-085, REQ-086, REQ-087, REQ-088, REQ-089
> Imports: `__future__ import annotations`, `json`, `re`, `dataclasses import dataclass`, `pathlib import Path`, `urllib.error import HTTPError, URLError`, `urllib.parse import urlencode`, `urllib.request import Request, urlopen`, `. import __version__, schema, settings`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`PUSHOVER_ENDPOINT`|var|pub|27|Official Pushover Messages API HTTPS endpoint.|DES-229|
|`PUSHOVER_TIMEOUT`|var|pub|31|Hardcoded Pushover HTTP request timeout in seconds.|DES-229|
|`TITLE_MAX_LENGTH`|var|pub|35|Maximum Pushover title length in characters per API specification.|REQ-085|
|`MESSAGE_MAX_LENGTH`|var|pub|39|Maximum Pushover message length in characters per API specification.|REQ-085|
|`PRIORITY_MIN`|var|pub|43|Minimum allowed Pushover priority level.|REQ-085|
|`PRIORITY_MAX`|var|pub|47|Maximum allowed Pushover priority level.|REQ-085|
|`EMERGENCY_PRIORITY`|var|pub|51|Pushover Emergency priority level requiring `retry` and `expire`.|REQ-087|
|`EMERGENCY_RETRY`|var|pub|55|Default retry interval in seconds for Emergency priority (`>= 30`).|REQ-087|
|`EMERGENCY_EXPIRE`|var|pub|59|Default expiration window in seconds for Emergency priority (`<= 10800`).|REQ-087|
|`USAGE`|var|pub|63|Usage string emitted on invalid `pushover` argument count.|REQ-085|
|`PushoverUsageError`|class|pub|69-77|Strict ASCII decimal integer pattern for CLI priority parsing.|REQ-085|
|`PushoverError`|class|pub|78-86|Signal configuration, credential, transport, HTTP, or API errors.|REQ-086, REQ-089|
|`PushoverResult`|class|pub|88-99|Structured confirmation returned by a successful Pushover delivery.|REQ-087, REQ-088|
|`parse_priority`|fn|pub|100-122|Parse and range-check one CLI priority string.|REQ-085|
|`parse_args`|fn|pub|123-153|Validate positional arguments of the `pushover` command locally.|REQ-083, REQ-085|
|`load_credentials`|fn|pub|154-202|Load and strictly validate Pushover settings from user configuration.|REQ-086|
|`build_payload`|fn|pub|203-208|||
|`_redact`|fn|priv|236-250|Build the Pushover Messages API form-urlencoded field dictionary.|DES-229, REQ-083, REQ-087, REQ-089|
|`_extract_api_errors`|fn|priv|251-269|Extract string items from a Pushover JSON error payload when present.|REQ-089|
|`send_notification`|fn|pub|270-275|||
|`send_from_config`|fn|pub|350-354|Send one Pushover notification over HTTPS using Python stdlib `urllib`.|DES-228, DES-229, REQ-087, REQ-088, REQ-089|

## `src/cli_skills/render.py` (Python, 196L, 13 symbols)
> Deterministic tree and table rendering primitives shared by every hierarchical command.
> Satisfies: DES-118, DES-119, DES-120, DES-127
> Imports: `__future__ import annotations`, `unicodedata`, `collections.abc import Iterable, Sequence`, `dataclasses import dataclass`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`BRANCH`|var|pub|19|Structural marker of a node with a later real sibling.||
|`LAST`|var|pub|21|Structural marker of the final real sibling.||
|`INDENT`|var|pub|23|Ancestor segment of a level without later real siblings.||
|`CONTINUE`|var|pub|25|Ancestor segment of a level with later real siblings.||
|`ROOT_DETAIL_INDENT`|var|pub|27|Detail indentation below an unconnected display root.||
|`Node`|class|pub|31-47|One real configuration node with attached details and real children.|DES-118, DES-119|
|`render_tree`|fn|pub|48-67|Render one configuration tree exactly as required by the prefix algorithm.|DES-118, DES-119, DES-127|
|`display_width`|fn|pub|68-84|Measure the terminal display width of one text value.|DES-120|
|`render_table`|fn|pub|85-118|Render one rectangular box-drawing table with measured column widths.|DES-120, DES-121, DES-123, DES-195, DES-196|
|`_emit_node`|fn|priv|119-142|Emit one real node, its attached details, and its real children.|DES-118, DES-119|
|`_border`|fn|priv|143-148|||
|`_row`|fn|priv|167-181|Build one table border line aligned with the measured column widths.|DES-120, DES-195, DES-196|
|`_check_line`|fn|priv|182-196|Enforce the single-physical-line invariant for one rendered string.|DES-118, DES-119|

## `src/cli_skills/schema.py` (Python, 534L, 39 symbols)
> Single canonical configuration schema, canonical path grammar, and typed value validation.
> Satisfies: DES-104, DES-107, DES-108, DES-109, DES-110, DES-112, DES-128, DES-134, DES-135, DES-225, DES-226
> Imports: `__future__ import annotations`, `json`, `dataclasses import dataclass`, `typing import Any`, `.targets import TARGETS`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`ROOT_LABEL`|var|pub|26|VIRTUAL display root label of both tree commands.|DES-107, DES-118|
|`KIND_SECTION`|var|pub|29|Node kind discriminating sections from leaf parameters.||
|`KIND_STRING`|var|pub|30|||
|`KIND_INTEGER`|var|pub|31|||
|`KIND_FLOAT`|var|pub|32|||
|`KIND_BOOLEAN`|var|pub|33|||
|`KIND_SELECTION`|var|pub|34|||
|`KIND_ARRAY`|var|pub|35|||
|`OP_APPEND`|var|pub|38|Canonical array operation tokens reserved for `--set`.||
|`OP_PLUS`|var|pub|39|||
|`OP_INSERT`|var|pub|40|||
|`STEP_TOKEN`|var|pub|43|Path step kinds produced by `parse_path`.||
|`STEP_INDEX`|var|pub|44|||
|`STEP_APPEND`|var|pub|45|||
|`STEP_INSERT`|var|pub|46|||
|`_Absent`|class|priv|49-55|Sentinel type marking a schema value without a declared default.||
|`SchemaError`|class|pub|60-68|Sentinel marking a schema value without a declared default.|DES-109, DES-112, DES-134|
|`Node`|class|pub|70-105|One schema node representing a section or a leaf parameter.|DES-104, DES-108, DES-125, DES-225, DES-226|
|`CLI_CONSTRAINTS`|var|pub|126|Displayed constraint of the `enabled` array items.||
|`ENABLED_ITEM`|var|pub|129|Schema node of one `Global:enabled` array item.||
|`ENABLED`|var|pub|143|Schema node of the `Global:enabled` selection array.|DES-108, DES-112|
|`PUSHOVER_TOKEN`|var|pub|157|Schema node of the `Global:pushover-token` application API token.|DES-132, DES-225|
|`PUSHOVER_USER`|var|pub|168|Schema node of the `Global:pushover-user` user or group key.|DES-132, DES-225|
|`PUSHOVER_PRIORITY`|var|pub|179|Schema node of the `Global:pushover-priority` default message priority.|DES-225, DES-226|
|`GLOBAL`|var|pub|192|Schema node of the `Global` section mapped to the configuration file root.|DES-107, DES-126, DES-225|
|`has_default`|fn|pub|205-215|Ordered top-level sections of the canonical schema.|DES-128|
|`default_value`|fn|pub|216-231|Build a fresh JSON-ready default value for one schema node.|DES-108, DES-128|
|`default_config`|fn|pub|232-242|Build the on-disk default configuration object.|DES-111|
|`example_value`|fn|pub|243-275|Build a schema-valid example value for one node.|DES-121, DES-129|
|`Step`|class|pub|277-290|One resolved canonical path step.||
|`Path`|class|pub|292-320|Fully resolved canonical configuration path.|DES-107, DES-109|
|`Path.display`|fn|pub|312-320|Return the canonical colon-separated path text.|DES-107, DES-129|
|`parse_index`|fn|pub|321-336|Parse one non-negative decimal array index.|DES-109, DES-134|
|`parse_path`|fn|pub|337-392|Resolve one canonical configuration path against the schema.|DES-104, DES-107, DES-109, DES-110, DES-134|
|`validate_value`|fn|pub|393-468|Validate one JSON value against a schema node.|DES-108, DES-109, DES-112, DES-226|
|`validate_config`|fn|pub|469-482|Validate a complete configuration object against the schema.|DES-112, DES-113, DES-114|
|`coerce_value`|fn|pub|483-503|Parse one command-line value into the schema type of a node.|DES-112, DES-114, DES-115, DES-129|
|`_find_section`|fn|priv|504-518|Resolve a top-level section token.||
|`_find_child`|fn|priv|519-534|Resolve one child token inside a section node.||

## `src/cli_skills/settings.py` (Python, 178L, 8 symbols)
> Persist user configuration including enabled CLI targets and Pushover settings.
> Satisfies: DES-047, DES-048, DES-131, DES-227
> Imports: `__future__ import annotations`, `json`, `os`, `stat`, `tempfile`, `pathlib import Path`, `typing import Any`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`CONFIG_RELATIVE`|var|pub|25|Configuration path relative to the user home directory.|DES-047|
|`config_path`|fn|pub|28-39|Resolve the user configuration file path.|DES-047|
|`_unique_strings`|fn|priv|40-59|Filter an arbitrary JSON value into unique non-empty strings.|DES-048|
|`_string_value`|fn|priv|66-75|Inclusive upper bound for normalized Pushover priorities.|DES-227|
|`_priority_value`|fn|priv|76-89|Normalize an arbitrary JSON value into a Pushover priority integer.|DES-227|
|`load_config`|fn|pub|90-122|Load the user configuration with normalized defaults for all `Global` keys.|DES-047, DES-048, DES-131, DES-227|
|`save_config`|fn|pub|123-158|Persist normalized configuration to the user configuration file.|DES-047, DES-048, DES-113, DES-114|
|`_sync_directory`|fn|priv|159-178|Flush a directory entry to disk when the platform supports it.|DES-113|

## `src/cli_skills/show.py` (Python, 307L, 14 symbols)
> Render packaged resource inventory, CLI configuration, and installation status.
> Satisfies: DES-065, DES-066, REQ-037, REQ-038, REQ-039, REQ-040
> Imports: `__future__ import annotations`, `collections.abc import Iterable, Sequence`, `pathlib import Path`, `typing import Any`, `.catalog import (`, `.settings import load_config`, `.targets import TARGETS, resolve_home`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`MAX_CELL_WIDTH`|var|pub|28|Maximum rendered width of one table cell in characters.||
|`STATUS_OK`|var|pub|30|Status value for a resource whose destination files match the package.||
|`STATUS_MISSING`|var|pub|32|Status value for a resource with missing destination directories or files.||
|`STATUS_STALE`|var|pub|34|Status value for a resource whose destination files differ from the package.||
|`_wrap`|fn|priv|37-70|Wrap one cell value into fixed-width lines on word boundaries.|DES-066|
|`render_table`|fn|pub|71-74|||
|`border`|fn|pub|97-99|Render a box-drawing-bordered grid table with aligned and wrapped cells.|DES-066, DES-195, DES-196|
|`render`|fn|pub|104-122|||
|`_resource_rows`|fn|priv|130-131|||
|`_cli_rows`|fn|priv|153-155|Build inventory rows from manifest catalog entries.|REQ-037|
|`_files_match`|fn|priv|180-203|Build CLI configuration rows from the adapter registry.|REQ-038, DES-092, REQ-040, REQ-082|
|`_skill_status`|fn|priv|204-233|Compare a packaged skill directory with its installed copy.|REQ-040, REQ-082, DES-217|
|`_install_rows`|fn|priv|234-237|||
|`build_show`|fn|pub|274-307|Build per-skill per-enabled-CLI installation status rows.|REQ-039, REQ-040, DES-065, REQ-037, REQ-038, REQ-042|

## `src/cli_skills/targets.py` (Python, 339L, 23 symbols)
> Provide per-CLI skill installation adapters.
> Satisfies: PRJ-010, PRJ-011, DES-049, DES-050, DES-051, DES-052, DES-053, DES-054, DES-090, DES-091, DES-237, DES-238, DES-092, DES-055, DES-056, DES-057, DES-058, DES-063, REQ-048, REQ-051, REQ-052
> Imports: `__future__ import annotations`, `shutil`, `abc import ABC, abstractmethod`, `collections.abc import Iterable`, `pathlib import Path`, `.catalog import DEBUG_FILE, SKILL_FILE, debug_overlay_bytes`

| Symbol | Kind | Vis | Lines | Brief | Satisfies |
|---|---|---|---|---|---|
|`resolve_home`|fn|pub|26-38|Resolve the user home directory used for destination paths.|DES-049|
|`sync_skill_tree`|fn|pub|39-90|Replace a destination skill directory with packaged contents.|DES-055, DES-056, DES-057, DES-063, REQ-080, REQ-081|
|`CliTarget`|class|pub|91-156|Abstract adapter for a supported CLI installation target.|DES-049, REQ-048|
|`CliTarget.skills_dir`|fn|pub|104-111|Resolve the CLI user-level skills destination directory.|DES-050, DES-051, DES-052, DES-053, DES-054|
|`CliTarget.install_skills`|fn|pub|112-132|Install packaged skill directories into this CLI destination.|DES-055, DES-056, DES-057, DES-063, REQ-080, REQ-081|
|`CliTarget.remove_skills`|fn|pub|133-156|Remove managed skill directories from this CLI destination.|REQ-048, REQ-051, REQ-052|
|`PiTarget`|class|pub|157-175|Installation adapter for the `pi` coding agent.|DES-050|
|`PiTarget.skills_dir`|fn|pub|166-175|Installation adapter for the `pi` coding agent.|DES-050|
|`OpenClawTarget`|class|pub|176-194|Installation adapter for the `openclaw` agent workspace.|DES-051|
|`OpenClawTarget.skills_dir`|fn|pub|185-194|Installation adapter for the `openclaw` agent workspace.|DES-051|
|`CodexTarget`|class|pub|195-213|Installation adapter for the `codex` CLI.|DES-052|
|`CodexTarget.skills_dir`|fn|pub|204-213|Installation adapter for the `codex` CLI.|DES-052|
|`CopilotTarget`|class|pub|214-232|Installation adapter for the `copilot` CLI.|DES-091|
|`CopilotTarget.skills_dir`|fn|pub|223-232|Installation adapter for the `copilot` CLI.|DES-091|
|`AntigravityTarget`|class|pub|233-251|Installation adapter for Google Antigravity.|DES-053|
|`AntigravityTarget.skills_dir`|fn|pub|242-251|Installation adapter for Google Antigravity.|DES-053|
|`OpenCodeTarget`|class|pub|252-270|Installation adapter for the `opencode` CLI.|DES-090|
|`OpenCodeTarget.skills_dir`|fn|pub|261-270|Installation adapter for the `opencode` CLI.|DES-090|
|`ClaudeTarget`|class|pub|271-289|Installation adapter for the `claude` CLI.|DES-054|
|`ClaudeTarget.skills_dir`|fn|pub|280-289|Installation adapter for the `claude` CLI.|DES-054|
|`MistralVibeTarget`|class|pub|290-310|Installation adapter for the Mistral Vibe CLI.|DES-237, DES-238|
|`MistralVibeTarget.skills_dir`|fn|pub|301-310|Installation adapter for the Mistral Vibe CLI.|DES-237, DES-238|
|`resolve_target`|fn|pub|330-339|Registry of supported CLI adapters keyed by canonical CLI name.|DES-049, DES-092, DES-238, REQ-026|

## `src/resources/__init__.py` (Python, 9L, 0 symbols)
> Mark `src/resources` as the bundled skills package `cli_skills.resources`.
> Satisfies: PRJ-006, PRJ-007, DES-020

---

## Requirement Traceability Index

| Requirement | Implementing Symbols |
|---|---|
| `CTN-006` | `src/cli_skills/core.py#_http_json (L149-166)`, `src/cli_skills/core.py#check_version (L284-345)` |
| `CTN-007` | `src/cli_skills/core.py#check_version (L284-345)` |
| `CTN-008` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-009` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-010` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-011` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-012` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-013` | `src/cli_skills/core.py#check_version (L284-345)` |
| `DES-018` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-019` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-020` | `src/cli_skills/catalog.py#RESOURCES_ROOT (L25)`, `src/resources/__init__.py#<file> (1)` |
| `DES-021` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-022` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-023` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-024` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-047` | `src/cli_skills/settings.py#<file> (1)`, `src/cli_skills/settings.py#CONFIG_RELATIVE (L25)`, `src/cli_skills/settings.py#config_path (L28-39)`, `src/cli_skills/settings.py#load_config (L90-122)`, `src/cli_skills/settings.py#save_config (L123-158)` |
| `DES-048` | `src/cli_skills/settings.py#<file> (1)`, `src/cli_skills/settings.py#_unique_strings (L40-59)`, `src/cli_skills/settings.py#load_config (L90-122)`, `src/cli_skills/settings.py#save_config (L123-158)` |
| `DES-049` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#resolve_home (L26-38)`, `src/cli_skills/targets.py#CliTarget (L91-156)`, `src/cli_skills/targets.py#resolve_target (L330-339)` |
| `DES-050` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.skills_dir (L104-111)`, `src/cli_skills/targets.py#PiTarget (L157-175)`, `src/cli_skills/targets.py#PiTarget.skills_dir (L166-175)` |
| `DES-051` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.skills_dir (L104-111)`, `src/cli_skills/targets.py#OpenClawTarget (L176-194)`, `src/cli_skills/targets.py#OpenClawTarget.skills_dir (L185-194)` |
| `DES-052` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.skills_dir (L104-111)`, `src/cli_skills/targets.py#CodexTarget (L195-213)`, `src/cli_skills/targets.py#CodexTarget.skills_dir (L204-213)` |
| `DES-053` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.skills_dir (L104-111)`, `src/cli_skills/targets.py#AntigravityTarget (L233-251)`, `src/cli_skills/targets.py#AntigravityTarget.skills_dir (L242-251)` |
| `DES-054` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.skills_dir (L104-111)`, `src/cli_skills/targets.py#ClaudeTarget (L271-289)`, `src/cli_skills/targets.py#ClaudeTarget.skills_dir (L280-289)` |
| `DES-055` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#install_target (L99-104)`, `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `DES-056` | `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `DES-057` | `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `DES-058` | `src/cli_skills/targets.py#<file> (1)` |
| `DES-062` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#install_target (L99-104)`, `src/cli_skills/installer.py#install_status_rows (L131-133)` |
| `DES-063` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `DES-064` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `DES-065` | `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `DES-066` | `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#_wrap (L37-70)`, `src/cli_skills/show.py#border (L97-99)` |
| `DES-067` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#SKILL_FILE (L29)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-068` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-069` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-070` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-071` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-072` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-073` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#SkillLayoutError (L56-65)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)`, `src/cli_skills/catalog.py#write_catalog (L357-359)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `DES-082` | `src/cli_skills/core.py#GITHUB_GIT_URL (L49)`, `src/cli_skills/core.py#_develop_argv (L52-69)`, `src/cli_skills/core.py#_latest_release_ref (L248-268)`, `src/cli_skills/core.py#_upgrade_command (L531-558)` |
| `DES-089` | `src/cli_skills/core.py#main (L652-762)` |
| `DES-090` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#OpenCodeTarget (L252-270)`, `src/cli_skills/targets.py#OpenCodeTarget.skills_dir (L261-270)` |
| `DES-091` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CopilotTarget (L214-232)`, `src/cli_skills/targets.py#CopilotTarget.skills_dir (L223-232)` |
| `DES-092` | `src/cli_skills/core.py#_unsupported (L403-414)`, `src/cli_skills/show.py#_files_match (L180-203)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#resolve_target (L330-339)` |
| `DES-103` | `src/cli_skills/core.py#UPGRADE_FORCE (L44)`, `src/cli_skills/core.py#_develop_argv (L52-69)`, `src/cli_skills/core.py#UPGRADE_DEVELOP_FORCE (L79)`, `src/cli_skills/core.py#_upgrade_command (L531-558)`, `src/cli_skills/core.py#main (L652-762)` |
| `DES-104` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#Node (L70-105)`, `src/cli_skills/schema.py#parse_path (L337-392)` |
| `DES-105` | `src/cli_skills/core.py#CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py#_configure (L559-621)`, `src/cli_skills/core.py#main (L652-762)` |
| `DES-106` | `src/cli_skills/core.py#CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py#_configure (L559-621)`, `src/cli_skills/core.py#main (L652-762)` |
| `DES-107` | `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#ROOT_LABEL (L26)`, `src/cli_skills/schema.py#GLOBAL (L192)`, `src/cli_skills/schema.py#Path (L292-320)`, `src/cli_skills/schema.py#Path.display (L312-320)`, `src/cli_skills/schema.py#parse_path (L337-392)` |
| `DES-108` | `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#Node (L70-105)`, `src/cli_skills/schema.py#ENABLED (L143)`, `src/cli_skills/schema.py#default_value (L216-231)`, `src/cli_skills/schema.py#validate_value (L393-468)` |
| `DES-109` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#ConfigError (L24-32)`, `src/cli_skills/configops.py#get_value (L100-113)`, `src/cli_skills/configops.py#_parse (L241-256)`, `src/cli_skills/configops.py#_navigate (L257-285)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#SchemaError (L60-68)`, `src/cli_skills/schema.py#Path (L292-320)`, `src/cli_skills/schema.py#parse_index (L321-336)`, `src/cli_skills/schema.py#parse_path (L337-392)`, `src/cli_skills/schema.py#validate_value (L393-468)` |
| `DES-110` | `src/cli_skills/configops.py#get_value (L100-113)`, `src/cli_skills/configops.py#apply_set (L114-156)`, `src/cli_skills/configops.py#_navigate (L257-285)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#parse_path (L337-392)` |
| `DES-111` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#ensure_initialized (L33-51)`, `src/cli_skills/configops.py#read_config (L52-65)`, `src/cli_skills/configops.py#read_raw (L66-78)`, `src/cli_skills/configops.py#set_path (L192-216)`, `src/cli_skills/configops.py#unset_path (L217-240)`, `src/cli_skills/core.py#_configure (L559-621)`, `src/cli_skills/schema.py#default_config (L232-242)` |
| `DES-112` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#read_strict (L79-99)`, `src/cli_skills/configops.py#apply_set (L114-156)`, `src/cli_skills/configops.py#set_path (L192-216)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#SchemaError (L60-68)`, `src/cli_skills/schema.py#ENABLED (L143)`, `src/cli_skills/schema.py#validate_value (L393-468)`, `src/cli_skills/schema.py#validate_config (L469-482)`, `src/cli_skills/schema.py#coerce_value (L483-503)` |
| `DES-113` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#set_path (L192-216)`, `src/cli_skills/configops.py#unset_path (L217-240)`, `src/cli_skills/schema.py#validate_config (L469-482)`, `src/cli_skills/settings.py#save_config (L123-158)`, `src/cli_skills/settings.py#_sync_directory (L159-178)` |
| `DES-114` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#ConfigError (L24-32)`, `src/cli_skills/configops.py#read_strict (L79-99)`, `src/cli_skills/configops.py#apply_unset (L157-191)`, `src/cli_skills/configops.py#set_path (L192-216)`, `src/cli_skills/configops.py#unset_path (L217-240)`, `src/cli_skills/schema.py#validate_config (L469-482)`, `src/cli_skills/schema.py#coerce_value (L483-503)`, `src/cli_skills/settings.py#save_config (L123-158)` |
| `DES-115` | `src/cli_skills/configops.py#read_config (L52-65)`, `src/cli_skills/configops.py#get_value (L100-113)`, `src/cli_skills/core.py#_configure (L559-621)`, `src/cli_skills/schema.py#coerce_value (L483-503)` |
| `DES-116` | `src/cli_skills/configops.py#read_raw (L66-78)`, `src/cli_skills/core.py#_configure (L559-621)` |
| `DES-117` | `src/cli_skills/configops.py#ConfigError (L24-32)`, `src/cli_skills/configops.py#_parse (L241-256)`, `src/cli_skills/core.py#_configure (L559-621)` |
| `DES-118` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#render_print (L33-47)`, `src/cli_skills/configview.py#build_print (L48-68)`, `src/cli_skills/configview.py#render_info (L69-81)`, `src/cli_skills/configview.py#build_info (L82-100)`, `src/cli_skills/render.py#<file> (1)`, `src/cli_skills/render.py#Node (L31-47)`, `src/cli_skills/render.py#render_tree (L48-67)`, `src/cli_skills/render.py#_emit_node (L119-142)`, `src/cli_skills/render.py#_check_line (L182-196)`, `src/cli_skills/schema.py#ROOT_LABEL (L26)` |
| `DES-119` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#_print_section (L101-124)`, `src/cli_skills/render.py#<file> (1)`, `src/cli_skills/render.py#Node (L31-47)`, `src/cli_skills/render.py#render_tree (L48-67)`, `src/cli_skills/render.py#_emit_node (L119-142)`, `src/cli_skills/render.py#_check_line (L182-196)` |
| `DES-120` | `src/cli_skills/render.py#<file> (1)`, `src/cli_skills/render.py#display_width (L68-84)`, `src/cli_skills/render.py#render_table (L85-118)`, `src/cli_skills/render.py#_row (L167-181)` |
| `DES-121` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#_print_leaf (L139-165)`, `src/cli_skills/configview.py#_print_array (L166-189)`, `src/cli_skills/render.py#render_table (L85-118)`, `src/cli_skills/schema.py#example_value (L243-275)` |
| `DES-122` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#render_print (L33-47)`, `src/cli_skills/configview.py#build_print (L48-68)`, `src/cli_skills/configview.py#_print_child (L125-138)`, `src/cli_skills/configview.py#_print_leaf (L139-165)`, `src/cli_skills/configview.py#_json (L323-334)` |
| `DES-123` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#render_print (L33-47)`, `src/cli_skills/configview.py#_print_child (L125-138)`, `src/cli_skills/configview.py#_print_leaf (L139-165)`, `src/cli_skills/configview.py#_print_array (L166-189)`, `src/cli_skills/configview.py#_require_item (L335-345)`, `src/cli_skills/render.py#render_table (L85-118)` |
| `DES-124` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#_print_child (L125-138)`, `src/cli_skills/configview.py#_print_leaf (L139-165)`, `src/cli_skills/configview.py#_selection_rows (L262-277)` |
| `DES-125` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#render_info (L69-81)`, `src/cli_skills/configview.py#build_info (L82-100)`, `src/cli_skills/configview.py#_info_section (L190-205)`, `src/cli_skills/configview.py#_info_child (L206-218)`, `src/cli_skills/configview.py#_info_leaf (L219-261)`, `src/cli_skills/configview.py#_allowed_rows (L278-294)`, `src/cli_skills/configview.py#_type_text (L295-306)`, `src/cli_skills/schema.py#Node (L70-105)` |
| `DES-126` | `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#render_info (L69-81)`, `src/cli_skills/configview.py#build_info (L82-100)`, `src/cli_skills/configview.py#_print_section (L101-124)`, `src/cli_skills/configview.py#_info_section (L190-205)`, `src/cli_skills/schema.py#GLOBAL (L192)` |
| `DES-127` | `src/cli_skills/configview.py#render_print (L33-47)`, `src/cli_skills/configview.py#build_print (L48-68)`, `src/cli_skills/configview.py#render_info (L69-81)`, `src/cli_skills/configview.py#build_info (L82-100)`, `src/cli_skills/configview.py#_print_section (L101-124)`, `src/cli_skills/render.py#<file> (1)`, `src/cli_skills/render.py#render_tree (L48-67)` |
| `DES-128` | `src/cli_skills/configops.py#apply_unset (L157-191)`, `src/cli_skills/configops.py#unset_path (L217-240)`, `src/cli_skills/configview.py#_info_leaf (L219-261)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#has_default (L205-215)`, `src/cli_skills/schema.py#default_value (L216-231)` |
| `DES-129` | `src/cli_skills/configops.py#apply_set (L114-156)`, `src/cli_skills/configview.py#<file> (1)`, `src/cli_skills/configview.py#_info_leaf (L219-261)`, `src/cli_skills/configview.py#_argument (L307-322)`, `src/cli_skills/schema.py#example_value (L243-275)`, `src/cli_skills/schema.py#Path.display (L312-320)`, `src/cli_skills/schema.py#coerce_value (L483-503)` |
| `DES-130` | `src/cli_skills/core.py#CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py#_configure (L559-621)`, `src/cli_skills/core.py#main (L652-762)` |
| `DES-131` | `src/cli_skills/core.py#_enable (L415-440)`, `src/cli_skills/core.py#_disable (L441-467)`, `src/cli_skills/settings.py#<file> (1)`, `src/cli_skills/settings.py#load_config (L90-122)` |
| `DES-132` | `src/cli_skills/configops.py#read_config (L52-65)`, `src/cli_skills/configview.py#_json (L323-334)`, `src/cli_skills/schema.py#PUSHOVER_TOKEN (L157)`, `src/cli_skills/schema.py#PUSHOVER_USER (L168)` |
| `DES-133` | `src/cli_skills/configview.py#<file> (1)` |
| `DES-134` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#get_value (L100-113)`, `src/cli_skills/configops.py#apply_set (L114-156)`, `src/cli_skills/configops.py#apply_unset (L157-191)`, `src/cli_skills/configops.py#_navigate (L257-285)`, `src/cli_skills/configops.py#_check_index (L286-308)`, `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#SchemaError (L60-68)`, `src/cli_skills/schema.py#parse_index (L321-336)`, `src/cli_skills/schema.py#parse_path (L337-392)` |
| `DES-135` | `src/cli_skills/configops.py#<file> (1)`, `src/cli_skills/configops.py#apply_set (L114-156)`, `src/cli_skills/configops.py#apply_unset (L157-191)`, `src/cli_skills/schema.py#<file> (1)` |
| `DES-157` | `src/cli_skills/catalog.py#RESOURCES_ROOT (L25)` |
| `DES-195` | `src/cli_skills/render.py#render_table (L85-118)`, `src/cli_skills/render.py#_row (L167-181)`, `src/cli_skills/show.py#border (L97-99)` |
| `DES-196` | `src/cli_skills/render.py#render_table (L85-118)`, `src/cli_skills/render.py#_row (L167-181)`, `src/cli_skills/show.py#border (L97-99)` |
| `DES-200` | `src/cli_skills/core.py#INSTALL_STATUS_HEADERS (L30)`, `src/cli_skills/core.py#_install (L468-495)` |
| `DES-203` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#DEBUG_FILE (L32)`, `src/cli_skills/catalog.py#validate_skill_layout (L77-105)` |
| `DES-204` | `src/cli_skills/catalog.py#<file> (1)` |
| `DES-217` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#debug_overlay_bytes (L106-128)`, `src/cli_skills/show.py#_skill_status (L204-233)` |
| `DES-218` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-219` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SEMVER_PATTERN (L53)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-220` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#_decode_block_scalar (L152-190)`, `src/cli_skills/catalog.py#_fold_block (L191-228)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-221` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#BLOCK_SCALAR_INDICATORS (L50)`, `src/cli_skills/catalog.py#_unquote_yaml_scalar (L129-151)`, `src/cli_skills/catalog.py#_decode_block_scalar (L152-190)`, `src/cli_skills/catalog.py#_fold_block (L191-228)`, `src/cli_skills/catalog.py#_parse_frontmatter (L229-279)`, `src/cli_skills/catalog.py#write_catalog (L357-359)` |
| `DES-222` | `src/cli_skills/catalog.py#<file> (1)`, `src/cli_skills/catalog.py#REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py#SEMVER_PATTERN (L53)`, `src/cli_skills/catalog.py#SkillFrontmatterError (L66-76)`, `src/cli_skills/catalog.py#validate_skill_frontmatter (L280-311)`, `src/cli_skills/catalog.py#write_catalog (L357-359)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `DES-225` | `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#Node (L70-105)`, `src/cli_skills/schema.py#PUSHOVER_TOKEN (L157)`, `src/cli_skills/schema.py#PUSHOVER_USER (L168)`, `src/cli_skills/schema.py#PUSHOVER_PRIORITY (L179)`, `src/cli_skills/schema.py#GLOBAL (L192)` |
| `DES-226` | `src/cli_skills/schema.py#<file> (1)`, `src/cli_skills/schema.py#Node (L70-105)`, `src/cli_skills/schema.py#PUSHOVER_PRIORITY (L179)`, `src/cli_skills/schema.py#validate_value (L393-468)` |
| `DES-227` | `src/cli_skills/settings.py#<file> (1)`, `src/cli_skills/settings.py#_string_value (L66-75)`, `src/cli_skills/settings.py#_priority_value (L76-89)`, `src/cli_skills/settings.py#load_config (L90-122)` |
| `DES-228` | `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#send_from_config (L350-354)` |
| `DES-229` | `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#PUSHOVER_ENDPOINT (L27)`, `src/cli_skills/pushover.py#PUSHOVER_TIMEOUT (L31)`, `src/cli_skills/pushover.py#_redact (L236-250)`, `src/cli_skills/pushover.py#send_from_config (L350-354)` |
| `DES-237` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#MistralVibeTarget (L290-310)`, `src/cli_skills/targets.py#MistralVibeTarget.skills_dir (L301-310)` |
| `DES-238` | `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#MistralVibeTarget (L290-310)`, `src/cli_skills/targets.py#MistralVibeTarget.skills_dir (L301-310)`, `src/cli_skills/targets.py#resolve_target (L330-339)` |
| `PRJ-006` | `src/resources/__init__.py#<file> (1)` |
| `PRJ-007` | `src/resources/__init__.py#<file> (1)` |
| `PRJ-009` | `src/cli_skills/installer.py#<file> (1)` |
| `PRJ-010` | `src/cli_skills/targets.py#<file> (1)` |
| `PRJ-011` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/targets.py#<file> (1)` |
| `REQ-001` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-002` | `src/cli_skills/core.py#PYPI_ENDPOINT (L24)`, `src/cli_skills/core.py#_http_json (L149-166)`, `src/cli_skills/core.py#fetch_pypi_latest (L167-184)`, `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-003` | `src/cli_skills/core.py#fetch_pypi_latest (L167-184)`, `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-004` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-005` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-006` | `src/cli_skills/core.py#_report_line (L269-283)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-007` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-008` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-009` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-010` | `src/cli_skills/core.py#UPGRADE (L39)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#_upgrade_command (L531-558)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-011` | `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-012` | `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-013` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-014` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-015` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-016` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-017` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-018` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-019` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-020` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-021` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-022` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-023` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-024` | `src/cli_skills/core.py#_enable (L415-440)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-025` | `src/cli_skills/core.py#_disable (L441-467)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-026` | `src/cli_skills/core.py#_unsupported (L403-414)`, `src/cli_skills/core.py#_enable (L415-440)`, `src/cli_skills/core.py#_disable (L441-467)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/targets.py#resolve_target (L330-339)` |
| `REQ-027` | `src/cli_skills/core.py#_enable (L415-440)`, `src/cli_skills/core.py#_disable (L441-467)` |
| `REQ-028` | `src/cli_skills/core.py#_enable (L415-440)`, `src/cli_skills/core.py#_disable (L441-467)` |
| `REQ-029` | `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#InstallSummary (L38-53)`, `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `REQ-030` | `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `REQ-031` | `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `REQ-032` | `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `REQ-034` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-035` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#InstallError (L28-36)`, `src/cli_skills/installer.py#install_target (L99-104)` |
| `REQ-037` | `src/cli_skills/core.py#_show (L518-530)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#_cli_rows (L153-155)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `REQ-038` | `src/cli_skills/core.py#_show (L518-530)`, `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#_files_match (L180-203)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `REQ-039` | `src/cli_skills/core.py#_show (L518-530)`, `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `REQ-040` | `src/cli_skills/show.py#<file> (1)`, `src/cli_skills/show.py#_files_match (L180-203)`, `src/cli_skills/show.py#_skill_status (L204-233)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `REQ-042` | `src/cli_skills/core.py#_show (L518-530)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/show.py#build_show (L274-307)` |
| `REQ-043` | `src/cli_skills/core.py#_post_upgrade_install (L357-381)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-044` | `src/cli_skills/core.py#_post_upgrade_install (L357-381)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-045` | `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-046` | `src/cli_skills/core.py#_post_upgrade_install (L357-381)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-047` | `src/cli_skills/core.py#_uninstall (L496-517)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_enabled (L209-210)` |
| `REQ-048` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_enabled (L209-210)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget (L91-156)`, `src/cli_skills/targets.py#CliTarget.remove_skills (L133-156)` |
| `REQ-051` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_enabled (L209-210)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.remove_skills (L133-156)` |
| `REQ-052` | `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#uninstall_enabled (L209-210)`, `src/cli_skills/targets.py#<file> (1)`, `src/cli_skills/targets.py#CliTarget.remove_skills (L133-156)` |
| `REQ-053` | `src/cli_skills/installer.py#<file> (1)` |
| `REQ-054` | `src/cli_skills/core.py#_uninstall (L496-517)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#UninstallSummary (L55-68)` |
| `REQ-055` | `src/cli_skills/core.py#_uninstall (L496-517)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-056` | `src/cli_skills/core.py#_uninstall (L496-517)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)` |
| `REQ-057` | `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#uninstall_target (L180-184)` |
| `REQ-058` | `src/cli_skills/core.py#_post_upgrade_install (L357-381)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-059` | `src/cli_skills/core.py#fetch_pypi_latest (L167-184)`, `src/cli_skills/core.py#check_version (L284-345)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-060` | `src/cli_skills/core.py#_report_line (L269-283)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-061` | `src/cli_skills/core.py#_http_json (L149-166)`, `src/cli_skills/core.py#_github_tag (L185-202)`, `src/cli_skills/core.py#fetch_github_latest (L203-223)`, `src/cli_skills/core.py#_report_line (L269-283)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-062` | `src/cli_skills/core.py#_github_tag (L185-202)`, `src/cli_skills/core.py#fetch_github_latest (L203-223)`, `src/cli_skills/core.py#_latest_release_ref (L248-268)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-063` | `src/cli_skills/core.py#GITHUB_GIT_URL (L49)`, `src/cli_skills/core.py#_develop_argv (L52-69)`, `src/cli_skills/core.py#UPGRADE_DEVELOP (L74)`, `src/cli_skills/core.py#fetch_github_latest (L203-223)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#_upgrade_command (L531-558)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-064` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-065` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-066` | `src/cli_skills/core.py#_failure_reason (L224-247)`, `src/cli_skills/core.py#_latest_release_ref (L248-268)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-067` | `src/cli_skills/core.py#UPGRADE_FORCE (L44)`, `src/cli_skills/core.py#_develop_argv (L52-69)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#_upgrade_command (L531-558)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-068` | `src/cli_skills/core.py#_develop_argv (L52-69)`, `src/cli_skills/core.py#UPGRADE_DEVELOP_FORCE (L79)`, `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#_upgrade_command (L531-558)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-069` | `src/cli_skills/core.py#_run_upgrade (L382-402)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-070` | `src/cli_skills/core.py#_report_line (L269-283)`, `src/cli_skills/core.py#main (L652-762)` |
| `REQ-071` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-077` | `src/cli_skills/core.py#check_version (L284-345)` |
| `REQ-078` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-079` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-080` | `src/cli_skills/catalog.py#DEBUG_FILE (L32)`, `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/installer.py#uninstall_target (L180-184)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `REQ-081` | `src/cli_skills/catalog.py#DEBUG_FILE (L32)`, `src/cli_skills/catalog.py#debug_overlay_bytes (L106-128)`, `src/cli_skills/core.py#_install (L468-495)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/installer.py#<file> (1)`, `src/cli_skills/installer.py#install_status_rows (L131-133)`, `src/cli_skills/installer.py#uninstall_target (L180-184)`, `src/cli_skills/targets.py#sync_skill_tree (L39-90)`, `src/cli_skills/targets.py#CliTarget.install_skills (L112-132)` |
| `REQ-082` | `src/cli_skills/catalog.py#debug_overlay_bytes (L106-128)`, `src/cli_skills/show.py#_files_match (L180-203)`, `src/cli_skills/show.py#_skill_status (L204-233)` |
| `REQ-083` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#parse_args (L123-153)`, `src/cli_skills/pushover.py#_redact (L236-250)` |
| `REQ-084` | `src/cli_skills/core.py#main (L652-762)` |
| `REQ-085` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#TITLE_MAX_LENGTH (L35)`, `src/cli_skills/pushover.py#MESSAGE_MAX_LENGTH (L39)`, `src/cli_skills/pushover.py#PRIORITY_MIN (L43)`, `src/cli_skills/pushover.py#PRIORITY_MAX (L47)`, `src/cli_skills/pushover.py#USAGE (L63)`, `src/cli_skills/pushover.py#PushoverUsageError (L69-77)`, `src/cli_skills/pushover.py#parse_priority (L100-122)`, `src/cli_skills/pushover.py#parse_args (L123-153)` |
| `REQ-086` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#PushoverError (L78-86)`, `src/cli_skills/pushover.py#load_credentials (L154-202)` |
| `REQ-087` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#EMERGENCY_PRIORITY (L51)`, `src/cli_skills/pushover.py#EMERGENCY_RETRY (L55)`, `src/cli_skills/pushover.py#EMERGENCY_EXPIRE (L59)`, `src/cli_skills/pushover.py#PushoverResult (L88-99)`, `src/cli_skills/pushover.py#_redact (L236-250)`, `src/cli_skills/pushover.py#send_from_config (L350-354)` |
| `REQ-088` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#PushoverResult (L88-99)`, `src/cli_skills/pushover.py#send_from_config (L350-354)` |
| `REQ-089` | `src/cli_skills/core.py#_pushover (L622-651)`, `src/cli_skills/core.py#main (L652-762)`, `src/cli_skills/pushover.py#<file> (1)`, `src/cli_skills/pushover.py#PushoverError (L78-86)`, `src/cli_skills/pushover.py#_redact (L236-250)`, `src/cli_skills/pushover.py#_extract_api_errors (L251-269)`, `src/cli_skills/pushover.py#send_from_config (L350-354)` |

### Uncovered SRS Requirements (122)
`CTN-001`, `CTN-002`, `CTN-003`, `CTN-004`, `CTN-005`, `CTN-010`, `DES-008`, `DES-014`, `DES-015`, `DES-016`, `DES-017`, `DES-077`, `DES-078`, `DES-079`, `DES-080`, `DES-084`, `DES-085`, `DES-086`, `DES-087`, `DES-094`, `DES-095`, `DES-096`, `DES-097`, `DES-098`, `DES-099`, `DES-100`, `DES-101`, `DES-102`, `DES-136`, `DES-137`, `DES-138`, `DES-139`, `DES-140`, `DES-141`, `DES-142`, `DES-143`, `DES-144`, `DES-147`, `DES-148`, `DES-149`, `DES-150`, `DES-151`, `DES-152`, `DES-153`, `DES-154`, `DES-155`, `DES-156`, `DES-158`, `DES-159`, `DES-161`, `DES-162`, `DES-163`, `DES-164`, `DES-165`, `DES-166`, `DES-167`, `DES-168`, `DES-170`, `DES-171`, `DES-172`, `DES-173`, `DES-174`, `DES-175`, `DES-186`, `DES-187`, `DES-188`, `DES-189`, `DES-190`, `DES-191`, `DES-192`, `DES-193`, `DES-198`, `DES-199`, `DES-201`, `DES-202`, `DES-205`, `DES-206`, `DES-207`, `DES-208`, `DES-209`, `DES-210`, `DES-211`, `DES-212`, `DES-213`, `DES-214`, `DES-215`, `DES-216`, `DES-223`, `DES-224`, `DES-230`, `DES-231`, `DES-232`, `DES-233`, `DES-234`, `DES-235`, `DES-236`, `DOC-001`, `DOC-002`, `DOC-003`, `DOC-004`, `DOC-005`, `DOC-006`, `PRJ-001`, `PRJ-002`, `PRJ-003`, `PRJ-004`, `PRJ-005`, `PRJ-012`, `PRJ-013`, `PRJ-014`, `PRJ-017`, `PRJ-018`, `PRJ-021`, `PRJ-022`, `PRJ-023`, `REQ-033`, `REQ-036`, `REQ-072`, `REQ-073`, `REQ-074`, `REQ-075`, `REQ-076`

### Orphan `@satisfies` IDs (0)
None.
