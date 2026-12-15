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

# __init__.py | Python | 13L | 0 symbols | 1 imports | 7 comments
> Path: `src/cli_skills/__init__.py`

## Imports
```
from .core import main
```


---

# __main__.py | Python | 11L | 0 symbols | 2 imports | 5 comments
> Path: `src/cli_skills/__main__.py`

## Imports
```
import sys
from .core import main
```


---

# catalog.py | Python | 376L | 21 symbols | 5 imports | 29 comments
> Path: `src/cli_skills/catalog.py`
- @brief Generate the skills manifest for `src/resources`.
- @details Deterministic generator for `src/resources/manifest.json`. Recursively
scans `src/resources/skills` for `SKILL.md` files, validates each
skill directory against the canonical support layout, parses YAML
frontmatter including double-quoted scalars and folded multi-line
blocks, validates all required frontmatter tags (`name`,
`description`, `argument-hint`, `version`, `usage`), and emits entries
sorted by relative path. Single maintenance path guaranteeing each
manifest description equals its source frontmatter `description`
string (exact match).
- @satisfies DES-018 DES-019 DES-021 DES-022 DES-023 DES-024 DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-203 DES-204 DES-217 DES-218 DES-219 DES-220 DES-221 DES-222

## Imports
```
from __future__ import annotations
import importlib.resources as ires
import json
import re
from pathlib import Path
```

## Definitions

- var `RESOURCES_ROOT = Path(str(ires.files("cli_skills.resources")))` (L25)
- @brief Bundled resources root resolved through the `cli_skills.resources` package.
- @details Setuptools maps `src/resources` to the `cli_skills/resources` distribution path, so the wheel installs no top-level `resources` package.
- @satisfies DES-020 DES-157
- var `MANIFEST_PATH = RESOURCES_ROOT / "manifest.json"` (L26)
- var `SKILL_FILE = "SKILL.md"` (L29)
- @brief Canonical name of the skill definition file at the skill root.
- @satisfies DES-067
- var `DEBUG_FILE = "DEBUG.md"` (L32)
- @brief Canonical name of the debug overlay file at the skill root.
- @details Packaged next to `SKILL.md`; appended to the installed `SKILL.md` only when installation runs with `--enable-skills-debug`, and never installed as a separate destination file.
- @satisfies DES-203 REQ-080 REQ-081
- var `SKILL_SUPPORT_DIRECTORIES = ("scripts", "references", "assets", "images")` (L35)
- @brief Canonical skill support subdirectory names allowed at the skill root.
- @details Any other root directory or non-`SKILL.md` root file violates DES-067.
- var `REFERENCE_SUPPORT_DIRECTORIES = ("images",)` (L38)
- @brief Canonical nested subdirectory names allowed directly under `references`.
- @details Any other nested directory under `references` violates DES-069 and DES-070.
- var `REQUIRED_FRONTMATTER_KEYS = (` (L41)
- @brief Mandatory YAML frontmatter tag names required in every bundled `SKILL.md`.
- @details Enforced during catalog generation by `validate_skill_frontmatter`.
- @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
- var `BLOCK_SCALAR_INDICATORS = frozenset({">", ">-", ">+", "|", "|-", "|+"})` (L50)
- @brief Supported YAML block-scalar header indicators handled by `_parse_frontmatter`.
- @details Covers folded (`>`, `>-`, `>+`) and literal (`|`, `|-`, `|+`) multi-line scalar blocks.
- @satisfies DES-221
- var `SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")` (L53)
- @brief Semantic version pattern `x.y.z` required for the frontmatter `version` tag.
- @details Matches three dot-separated decimal integers without prefixes or suffixes.
- @satisfies DES-219 DES-222
### class `class SkillLayoutError(ValueError)` : ValueError (L56-63)
- @brief Signal a bundled skill layout that violates the canonical support layout.
- @details Raised by `validate_skill_layout` when a skill root contains an entry outside the canonical support subdirectories or when `references` contains a non-canonical subdirectory.
- @satisfies DES-073

### class `class SkillFrontmatterError(ValueError)` : ValueError (L66-74)
- @brief Signal a bundled skill layout that violates the canonical support layout.
- @brief Signal a bundled skill `SKILL.md` frontmatter contract violation.
- @details Raised by `validate_skill_layout` when a skill root contains an
entry outside the canonical support subdirectories or when
`references` contains a non-canonical subdirectory.
- @details Raised by `validate_skill_frontmatter` when a skill omits any mandatory frontmatter tag (`name`, `description`, `argument-hint`, `version`, `usage`), leaves a mandatory tag blank, or declares a `version` outside the `x.y.z` semantic version syntax.
- @satisfies DES-073
- @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222

### fn `def validate_skill_layout(skill_dir: Path) -> None` (L77-103)
- @brief Signal a bundled skill `SKILL.md` frontmatter contract violation.
- @brief Validate a bundled skill directory against the canonical support layout.
- @details Raised by `validate_skill_frontmatter` when a skill omits any
mandatory frontmatter tag (`name`, `description`, `argument-hint`,
`version`, `usage`), leaves a mandatory tag blank, or declares a
`version` outside the `x.y.z` semantic version syntax.
- @details Accepts `SKILL.md` and `DEBUG.md` plus the canonical support subdirectories at the skill root; accepts only `images` as a nested directory directly under `references`. Non-canonical root files and directories are rejected. Complexity O(E) where E is the number of root entries plus direct `references` entries.
- @param skill_dir {Path} Packaged skill directory containing `SKILL.md`.
- @return {None}
- @throws {SkillLayoutError} When a root entry or a nested `references` directory violates DES-067 through DES-072.
- @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
- @satisfies DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-203
- @pre `skill_dir` MUST be an existing directory.
- @post The directory layout is canonical or an exception is raised.

### fn `def debug_overlay_bytes(skill_dir: Path) -> bytes` (L106-126)
- @brief Build the canonical debug-appended `SKILL.md` bytes for one skill.
- @details Single combine algorithm shared by installation and installation-status comparison: the packaged `SKILL.md` bytes, normalized to end with exactly one newline, followed by one blank line and the packaged `DEBUG.md` bytes verbatim. The overlay is additive and never alters the operative skill text.
- @param skill_dir {Path} Packaged skill directory holding `SKILL.md` and `DEBUG.md`.
- @return {bytes} Debug-appended `SKILL.md` content.
- @throws {OSError} When `SKILL.md` or `DEBUG.md` cannot be read.
- @satisfies DES-217 REQ-081 REQ-082
- @pre `skill_dir` MUST contain the `SKILL.md` and `DEBUG.md` root files.
- @post The returned bytes are deterministic for identical packaged files.

### fn `def _unquote_yaml_scalar(raw: str) -> str` `priv` (L129-149)
- @brief Decode a single-line YAML scalar value into plain text.
- @details Decodes double-quoted scalars with JSON escape semantics (falling back to quote stripping on non-JSON escape sequences), decodes single-quoted scalars by unescaping doubled single quotes, and returns unquoted scalars unchanged. Complexity O(N) for scalar length N.
- @param raw {str} Trimmed raw scalar token from a frontmatter line.
- @return {str} Unquoted scalar text.
- @satisfies DES-221

### fn `def _decode_block_scalar(block_lines: list[str], indicator: str) -> str` `priv` (L152-188)
- @brief Decode indented YAML block-scalar lines into normalized text.
- @details Computes the minimum leading-space indentation across non-blank lines and strips that common prefix. Applies YAML block-scalar chomping: the clip default keeps one trailing newline, `-` strips every trailing newline, and `+` keeps every trailing blank line as a newline. Lines are joined with newlines for literal (`|`) indicators. For folded (`>`) indicators consecutive content lines at the block indentation are joined with single spaces, a run of N blank lines between content lines becomes N newlines, and lines indented deeper than the block indentation keep their own line breaks verbatim. Complexity O(N) over total block characters.
- @param block_lines {list[str]} Raw indented and blank lines belonging to the block scalar.
- @param indicator {str} YAML block-scalar header indicator (`>`, `>-`, `>+`, `|`, `|-`, `|+`).
- @return {str} Decoded multi-line or folded scalar string with the chomped trailing newline; empty string when no non-blank line is present.
- @satisfies DES-220 DES-221

### fn `def _fold_block(content: list[str]) -> str` `priv` (L191-226)
- @brief Fold dedented block-scalar content lines per YAML folded style.
- @details Emits content lines in order. A run of N blank lines before a content line contributes N newline characters instead of a space; when that run follows content and the next content line is indented deeper than the block indentation, or follows such a line, one additional newline preserves its own line break; the first content line is emitted verbatim; any other adjacent content line is joined with one space. Complexity O(N) over the total characters of `content`.
- @param content {list[str]} Dedented, non-trailing-blank-free block lines; may contain interior blank lines.
- @return {str} Folded block text without the chomped trailing newline.
- @satisfies DES-220 DES-221

### fn `def _parse_frontmatter(text: str) -> dict[str, str]` `priv` (L229-277)
- @brief Parse top-level key/value fields from a YAML frontmatter block.
- @details Scans lines between the opening and closing `---` delimiters. Ignores blank lines, comment lines, and stray indented lines so indented block content is never misinterpreted as frontmatter keys. Decodes single-line quoted or plain scalars via `_unquote_yaml_scalar` and multi-line folded or literal blocks via `_decode_block_scalar`. Complexity O(L) for L frontmatter lines.
- @param text {str} Raw file text (UTF-8).
- @return {dict[str, str]} Top-level frontmatter key-to-string mapping; empty when opening or closing `---` delimiters are absent.
- @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-221
- @pre `text` MUST be a string.

### fn `def validate_skill_frontmatter(skill_path: Path, meta: dict[str, str]) -> None` (L280-309)
- @brief Validate parsed frontmatter metadata for one bundled `SKILL.md`.
- @details Verifies that every tag in `REQUIRED_FRONTMATTER_KEYS` is present and non-empty after whitespace stripping, and that `version` matches the semantic version pattern `x.y.z`. Complexity O(K) for K required keys.
- @param skill_path {Path} Path of the `SKILL.md` file being validated.
- @param meta {dict[str, str]} Parsed frontmatter key/value mapping from `_parse_frontmatter`.
- @return {None}
- @throws {SkillFrontmatterError} When any mandatory tag is missing or empty, or when `version` does not match `x.y.z`.
- @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
- @pre `meta` MUST be the mapping returned by `_parse_frontmatter`.
- @post All required frontmatter tags are present and syntactically valid, or `SkillFrontmatterError` is raised.

### fn `def _discover_skills(root: Path) -> list[Path]` `priv` (L312-322)
- @brief Discover `SKILL.md` files under `root/skills`.
- @details Recursively collects every file named `SKILL.md`, sorted by path.
- @param root {Path} Resources root directory.
- @return {List[Path]} Sorted `SKILL.md` file paths.

### fn `def build_catalog(resources_root: Path = RESOURCES_ROOT,) -> dict[str, list[dict[str, str]]]` (L325-354)
- @brief Build the skills catalog dictionary.
- @details Validates each skill directory layout and YAML frontmatter contract, extracts frontmatter metadata, and emits entries sorted by relative path. Complexity O(S * L) for S skills of L lines.
- @param resources_root {Path} Resources root directory to scan.
- @return {Dict[str, List[Dict[str, str]]]} Catalog with a `skills` list; each entry contains `file`, `name`, `description`.
- @throws {SkillLayoutError} When a discovered skill directory violates the canonical support layout.
- @throws {SkillFrontmatterError} When a discovered `SKILL.md` omits any mandatory frontmatter tag or declares a non-semver `version`.
- @satisfies DES-018 DES-019 DES-021 DES-022 DES-023 DES-024 DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-218 DES-219 DES-220 DES-221 DES-222

### fn `def write_catalog(resources_root: Path = RESOURCES_ROOT, dest: Path = MANIFEST_PATH,) -> Path` (L357-376)
- @brief Write the catalog to the JSON manifest file.
- @details Serializes `build_catalog` output deterministically with UTF-8 encoding, two-space indent, no ASCII escaping, and trailing newline.
- @param resources_root {Path} Resources root directory to scan.
- @param dest {Path} Destination JSON manifest file path.
- @return {Path} The written manifest file path.
- @satisfies DES-021

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`RESOURCES_ROOT`|var|pub|25||
|`MANIFEST_PATH`|var|pub|26||
|`SKILL_FILE`|var|pub|29||
|`DEBUG_FILE`|var|pub|32||
|`SKILL_SUPPORT_DIRECTORIES`|var|pub|35||
|`REFERENCE_SUPPORT_DIRECTORIES`|var|pub|38||
|`REQUIRED_FRONTMATTER_KEYS`|var|pub|41||
|`BLOCK_SCALAR_INDICATORS`|var|pub|50||
|`SEMVER_PATTERN`|var|pub|53||
|`SkillLayoutError`|class|pub|56-63|class SkillLayoutError(ValueError)|
|`SkillFrontmatterError`|class|pub|66-74|class SkillFrontmatterError(ValueError)|
|`validate_skill_layout`|fn|pub|77-103|def validate_skill_layout(skill_dir: Path) -> None|
|`debug_overlay_bytes`|fn|pub|106-126|def debug_overlay_bytes(skill_dir: Path) -> bytes|
|`_unquote_yaml_scalar`|fn|priv|129-149|def _unquote_yaml_scalar(raw: str) -> str|
|`_decode_block_scalar`|fn|priv|152-188|def _decode_block_scalar(block_lines: list[str], indicato...|
|`_fold_block`|fn|priv|191-226|def _fold_block(content: list[str]) -> str|
|`_parse_frontmatter`|fn|priv|229-277|def _parse_frontmatter(text: str) -> dict[str, str]|
|`validate_skill_frontmatter`|fn|pub|280-309|def validate_skill_frontmatter(skill_path: Path, meta: di...|
|`_discover_skills`|fn|priv|312-322|def _discover_skills(root: Path) -> list[Path]|
|`build_catalog`|fn|pub|325-354|def build_catalog(resources_root: Path = RESOURCES_ROOT,)...|
|`write_catalog`|fn|pub|357-376|def write_catalog(resources_root: Path = RESOURCES_ROOT, ...|


---

# configops.py | Python | 308L | 13 symbols | 6 imports | 14 comments
> Path: `src/cli_skills/configops.py`
- @brief Validated, atomic configuration reads and mutations over the canonical schema.
- @details Every configuration command bootstraps the global configuration file
from schema defaults when it is missing, resolves canonical paths
through `schema.parse_path`, validates the whole resulting
configuration with `schema.validate_config`, and persists it through
the atomic writer in `settings.save_config`. Reads tolerate malformed
content; mutations fail without writing when the stored configuration
or the requested operation violates the schema.
- @satisfies DES-104 DES-109 DES-111 DES-112 DES-113 DES-114 DES-134 DES-135

## Imports
```
from __future__ import annotations
import copy
import json
from pathlib import Path
from typing import Any
from . import schema, settings
```

## Definitions

### class `class ConfigError(RuntimeError)` : RuntimeError (L24-30)
- @brief Signal a configuration read, resolution, or persistence failure.
- @details Converted by the CLI layer into a stderr diagnostic and exit status 1. No configuration mutation has occurred when raised.
- @satisfies DES-109 DES-114 DES-117

### fn `def ensure_initialized(home: Path | None = None) -> Path` (L33-49)
- @brief Signal a configuration read, resolution, or persistence failure.
- @brief Create the configuration directory and file from schema defaults.
- @details Converted by the CLI layer into a stderr diagnostic and exit
status 1. No configuration mutation has occurred when raised.
- @details Existing files are never overwritten, so a valid configuration survives every configuration command.
- @param home {Path | None} Optional home-directory override.
- @return {Path} Existing or newly initialized configuration file path.
- @throws {OSError} When directory creation or initialization writing fails.
- @satisfies DES-109 DES-114 DES-117
- @satisfies DES-111

### fn `def read_config(home: Path | None = None) -> dict[str, Any]` (L52-63)
- @brief Read the configuration with normalized defaults for display commands.
- @details Bootstraps a missing file, then delegates to the tolerant loader so `--print`, `--info`, and `--get` never fail on foreign content.
- @param home {Path | None} Optional home-directory override.
- @return {dict[str, Any]} Normalized configuration object.
- @throws {OSError} When the configuration cannot be initialized.
- @satisfies DES-111 DES-115 DES-132

### fn `def read_raw(home: Path | None = None) -> bytes` (L66-76)
- @brief Read the unmodified on-disk configuration bytes.
- @details Bootstraps a missing file from schema defaults, then returns the stored bytes without parsing, reformatting, or tree decoration.
- @param home {Path | None} Optional home-directory override.
- @return {bytes} Raw configuration file content.
- @throws {OSError} When initialization or reading fails.
- @satisfies DES-111 DES-116

### fn `def read_strict(home: Path | None = None) -> dict[str, Any]` (L79-97)
- @brief Read and strictly validate the configuration before a mutation.
- @details Bootstraps a missing file, decodes the stored JSON, and rejects malformed payloads, unknown keys, and invalid values.
- @param home {Path | None} Optional home-directory override.
- @return {dict[str, Any]} Schema-valid configuration object.
- @throws {ConfigError} When the file is unreadable, undecodable, or schema-invalid.
- @satisfies DES-112 DES-114

### fn `def get_value(config: dict[str, Any], path: schema.Path) -> Any` (L100-111)
- @brief Read the value addressed by a resolved path.
- @details Rejects array operations, unknown keys, and out-of-range indices before returning the value. Complexity O(S) over path steps.
- @param config {dict[str, Any]} Configuration object.
- @param path {schema.Path} Resolved canonical path.
- @return {Any} Addressed JSON value.
- @throws {ConfigError} For array operations or missing/out-of-range targets.
- @satisfies DES-109 DES-110 DES-115 DES-134

### fn `def apply_set(config: dict[str, Any], path: schema.Path, text: str) -> dict[str, Any]` (L114-154)
- @brief Apply one `--set` operation and return a new configuration object.
- @details Parses the argument into the schema type of the addressed node, replaces, appends, or inserts exactly one value, then validates the whole result. The input object is never mutated.
- @param config {dict[str, Any]} Current schema-valid configuration.
- @param path {schema.Path} Resolved canonical path.
- @param text {str} Raw command-line value.
- @return {dict[str, Any]} New validated configuration object.
- @throws {schema.SchemaError} When the value violates the schema.
- @throws {ConfigError} When the path cannot be navigated or an index is out of range.
- @satisfies DES-110 DES-112 DES-129 DES-134 DES-135

### fn `def apply_unset(config: dict[str, Any], path: schema.Path) -> dict[str, Any]` (L157-189)
- @brief Apply one `--unset` operation and return a new configuration object.
- @details Array indices delete exactly one element and compact later indices; resettable values restore the declared schema default. Values without a schema default are rejected. The input object is never mutated.
- @param config {dict[str, Any]} Current schema-valid configuration.
- @param path {schema.Path} Resolved canonical path.
- @return {dict[str, Any]} New validated configuration object.
- @throws {ConfigError} For array operations, missing targets, out-of-range indices, and values without a declared default.
- @satisfies DES-114 DES-128 DES-134 DES-135

### fn `def set_path(path_text: str, value_text: str, home: Path | None = None) -> schema.Path` (L192-214)
- @brief Resolve one `--set` path, validate the result, and persist atomically.
- @details Reads the configuration strictly, applies the operation in memory, and writes only after full schema validation succeeds.
- @param path_text {str} Canonical colon-separated path.
- @param value_text {str} Raw command-line value.
- @param home {Path | None} Optional home-directory override.
- @return {schema.Path} Resolved path that was written.
- @throws {ConfigError} When resolution, validation, or persistence fails.
- @satisfies DES-111 DES-112 DES-113 DES-114

### fn `def unset_path(path_text: str, home: Path | None = None) -> schema.Path` (L217-238)
- @brief Resolve one `--unset` path, validate the result, and persist atomically.
- @details Reads the configuration strictly, applies the reset or deletion in memory, and writes only after full schema validation succeeds.
- @param path_text {str} Canonical colon-separated path.
- @param home {Path | None} Optional home-directory override.
- @return {schema.Path} Resolved path that was written.
- @throws {ConfigError} When resolution, validation, or persistence fails.
- @satisfies DES-111 DES-113 DES-114 DES-128

### fn `def _parse(path_text: str) -> schema.Path` `priv` (L241-254)
- @brief Resolve a canonical path and normalize schema errors.
- @details Keeps the public operation API uniform: every resolution failure surfaces as `ConfigError` instead of a raw `SchemaError`.
- @param path_text {str} Canonical colon-separated path.
- @return {schema.Path} Resolved path.
- @throws {ConfigError} When the path is empty or schema-invalid.
- @satisfies DES-109 DES-117

### fn `def _navigate(config: dict[str, Any], path: schema.Path, steps: tuple[schema.Step, ...]) -> Any` `priv` (L257-283)
- @brief Walk resolved path steps over the configuration object.
- @details Token steps index mappings; index steps index arrays with bounds validation; append and insert steps are rejected as unreadable.
- @param config {dict[str, Any]} Configuration object.
- @param path {schema.Path} Owning path used in diagnostics.
- @param steps {tuple[schema.Step, ...]} Steps to consume.
- @return {Any} Value or container reached by the steps.
- @throws {ConfigError} For missing keys, non-container values, operations, and out-of-range indices.
- @satisfies DES-109 DES-110 DES-134

### fn `def _check_index(path: schema.Path, step: schema.Step, length: int, insert: bool) -> None` `priv` (L286-308)
- @brief Validate one array index against the current array length.
- @details Read, replace, and delete require `0 <= Idx < length`; insertion requires `0 <= Idx <= length`. Diagnostics name the path, the rejected index, the valid range, and the append option.
- @param path {schema.Path} Owning path used in diagnostics.
- @param step {schema.Step} Index or insertion step to validate.
- @param length {int} Current array length.
- @param insert {bool} When `True`, validate insertion bounds.
- @return {None}
- @throws {ConfigError} When the index is out of range.
- @satisfies DES-134

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`ConfigError`|class|pub|24-30|class ConfigError(RuntimeError)|
|`ensure_initialized`|fn|pub|33-49|def ensure_initialized(home: Path | None = None) -> Path|
|`read_config`|fn|pub|52-63|def read_config(home: Path | None = None) -> dict[str, Any]|
|`read_raw`|fn|pub|66-76|def read_raw(home: Path | None = None) -> bytes|
|`read_strict`|fn|pub|79-97|def read_strict(home: Path | None = None) -> dict[str, Any]|
|`get_value`|fn|pub|100-111|def get_value(config: dict[str, Any], path: schema.Path) ...|
|`apply_set`|fn|pub|114-154|def apply_set(config: dict[str, Any], path: schema.Path, ...|
|`apply_unset`|fn|pub|157-189|def apply_unset(config: dict[str, Any], path: schema.Path...|
|`set_path`|fn|pub|192-214|def set_path(path_text: str, value_text: str, home: Path ...|
|`unset_path`|fn|pub|217-238|def unset_path(path_text: str, home: Path | None = None) ...|
|`_parse`|fn|priv|241-254|def _parse(path_text: str) -> schema.Path|
|`_navigate`|fn|priv|257-283|def _navigate(config: dict[str, Any], path: schema.Path, ...|
|`_check_index`|fn|priv|286-308|def _check_index(path: schema.Path, step: schema.Step, le...|


---

# configview.py | Python | 345L | 19 symbols | 6 imports | 23 comments
> Path: `src/cli_skills/configview.py`
- @brief Build `--print` and `--info` node trees from the canonical schema.
- @details Both commands render the same real configuration nodes through
`render.render_tree`; only heading and detail formatters differ.
Every command example is built from schema example values and
shell-quoted so it stays copy/pasteable and type-valid.
- @satisfies DES-118 DES-119 DES-121 DES-122 DES-123 DES-124 DES-125 DES-126 DES-129 DES-133

## Imports
```
from __future__ import annotations
import json
import shlex
from typing import Any
from . import configops, schema
from .render import Node, render_table, render_tree
```

## Definitions

- var `PRINT_ROOT = f"{schema.ROOT_LABEL} - Current configuration"` (L21)
- @brief Heading of the `--print` display root.
- var `INFO_ROOT = f"{schema.ROOT_LABEL} - Configuration schema reference"` (L23)
- @brief Heading of the `--info` display root.
### fn `def render_print(config: dict[str, Any], path_text: str | None = None) -> str` (L33-45)
- @brief Headers of the allowed-values table rendered by `--info`.
- @brief Render the `--print` tree for the whole configuration or one subtree.
- @details Builds the node tree with `build_print` and renders it with the shared deterministic renderer.
- @param config {dict[str, Any]} Configuration object to display.
- @param path_text {str | None} Optional canonical path limiting the output.
- @return {str} Rendered tree text without trailing newline.
- @throws {schema.SchemaError} When the path cannot be resolved.
- @throws {configops.ConfigError} When the addressed value is unreadable.
- @satisfies DES-118 DES-122 DES-123 DES-127

### fn `def build_print(config: dict[str, Any], path_text: str | None = None) -> Node` (L48-66)
- @brief Build the `--print` node tree for the whole configuration or one subtree.
- @details Without a path the display root carries every section; with a path the requested node becomes the marker-free display root.
- @param config {dict[str, Any]} Configuration object to display.
- @param path_text {str | None} Optional canonical path limiting the output.
- @return {Node} Display root node.
- @throws {schema.SchemaError} When the path cannot be resolved.
- @throws {configops.ConfigError} When the addressed value is unreadable.
- @satisfies DES-118 DES-122 DES-127

### fn `def render_info(path_text: str | None = None) -> str` (L69-79)
- @brief Render the `--info` tree for the whole schema or one subtree.
- @details Uses the same renderer and node topology as `--print`, with schema headings, defaults, and command examples as attached details.
- @param path_text {str | None} Optional canonical path limiting the output.
- @return {str} Rendered tree text without trailing newline.
- @throws {schema.SchemaError} When the path cannot be resolved.
- @satisfies DES-118 DES-125 DES-126 DES-127

### fn `def build_info(path_text: str | None = None) -> Node` (L82-98)
- @brief Build the `--info` node tree for the whole schema or one subtree.
- @details Schema documentation needs no stored configuration, so the tree is derived from the canonical schema alone.
- @param path_text {str | None} Optional canonical path limiting the output.
- @return {Node} Display root node.
- @throws {schema.SchemaError} When the path cannot be resolved.
- @satisfies DES-118 DES-125 DES-126 DES-127

### fn `def _print_section(node: schema.Node, tokens: tuple[str, ...], value: Any) -> Node` `priv` (L101-122)
- @brief Build one `--print` section node with its real children.
- @details The heading carries the exact token, the canonical path badge, and the English description; children keep canonical schema order.
- @param node {schema.Node} Section node to render.
- @param tokens {tuple[str, ...]} Canonical tokens of the section.
- @param value {Any} Stored value of the section mapping.
- @return {Node} Render node for the section.
- @satisfies DES-119 DES-126 DES-127

### fn `def _print_child(node: schema.Node, tokens: tuple[str, ...], value: Any) -> Node` `priv` (L125-136)
- @brief Build one `--print` child node, dispatching sections and parameters.
- @param node {schema.Node} Child schema node.
- @param tokens {tuple[str, ...]} Canonical tokens of the child.
- @param value {Any} Stored value of the child.
- @return {Node} Render node for the child.
- @satisfies DES-122 DES-123 DES-124

### fn `def _print_leaf(node: schema.Node, tokens: tuple[str, ...], value: Any) -> Node` `priv` (L139-163)
- @brief Build one `--print` parameter node with its attached detail lines.
- @details Scalar values render as JSON with a default/custom marker; selections attach a `Sel | Value` table; non-empty arrays attach an `Idx | Value` table; empty arrays attach a complete `--set` hint.
- @param node {schema.Node} Parameter schema node.
- @param tokens {tuple[str, ...]} Canonical tokens of the parameter.
- @param value {Any} Stored value of the parameter.
- @return {Node} Render node for the parameter.
- @satisfies DES-121 DES-122 DES-123 DES-124

### fn `def _print_array(node: schema.Node, label: str, display: str, value: Any) -> Node` `priv` (L166-187)
- @brief Build one `--print` array parameter node.
- @details Non-empty arrays expose the row target and an `Idx | Value` table with contiguous zero-based indices; empty arrays expose a complete, schema-valid `--set` hint without any table.
- @param node {schema.Node} Array schema node.
- @param label {str} Rendered parameter label.
- @param display {str} Canonical path of the array parameter.
- @param value {Any} Stored array value.
- @return {Node} Render node for the array parameter.
- @satisfies DES-121 DES-123

### fn `def _info_section(node: schema.Node, tokens: tuple[str, ...]) -> Node` `priv` (L190-203)
- @brief Build one `--info` section node with its real children.
- @details The section badge precedes the `Reset block` detail; branch metadata is emitted before the real children.
- @param node {schema.Node} Section node to document.
- @param tokens {tuple[str, ...]} Canonical tokens of the section.
- @return {Node} Render node for the section.
- @satisfies DES-125 DES-126

### fn `def _info_child(node: schema.Node, tokens: tuple[str, ...]) -> Node` `priv` (L206-216)
- @brief Build one `--info` child node, dispatching sections and parameters.
- @param node {schema.Node} Child schema node.
- @param tokens {tuple[str, ...]} Canonical tokens of the child.
- @return {Node} Render node for the child.
- @satisfies DES-125

### fn `def _info_leaf(node: schema.Node, tokens: tuple[str, ...]) -> Node` `priv` (L219-259)
- @brief Build one `--info` parameter node with attached schema details.
- @details Emits the declared default with its reset command, full command examples for the addressed value, and the allowed-value table for selections. Required values without defaults never advertise reset.
- @param node {schema.Node} Parameter schema node.
- @param tokens {tuple[str, ...]} Canonical tokens of the parameter.
- @return {Node} Render node for the parameter.
- @satisfies DES-125 DES-128 DES-129

### fn `def _selection_rows(node: schema.Node, current: Any) -> list[tuple[str, str]]` `priv` (L262-275)
- @brief Build `Sel | Value` rows with exactly one active selection row.
- @details Every declared choice produces one row; a stored value outside the declared choices is appended so exactly one row stays active.
- @param node {schema.Node} Selection schema node.
- @param current {Any} Stored value of the selection.
- @return {list[tuple[str, str]]} `(marker, JSON value)` rows.
- @satisfies DES-124

### fn `def _allowed_rows(node: schema.Node, default: Any) -> list[tuple[str, str, str]]` `priv` (L278-292)
- @brief Build `Value | Default | Meaning` rows for one selection node.
- @details The default column reports whether a row equals the declared default; an array item without a default reports `no` everywhere.
- @param node {schema.Node} Selection schema node.
- @param default {Any} Declared default value or `schema.NO_DEFAULT`.
- @return {list[tuple[str, str, str]]} Allowed-value table rows.
- @satisfies DES-125

### fn `def _type_text(node: schema.Node) -> str` `priv` (L295-304)
- @brief Format the bracketed schema type and constraint text of one node.
- @param node {schema.Node} Schema node to describe.
- @return {str} `type: constraints` or just `type`.
- @satisfies DES-125

### fn `def _argument(node: schema.Node, value: Any) -> str` `priv` (L307-320)
- @brief Format one command-line argument as a shell-safe literal.
- @details String and selection values pass as literal text; every other type is JSON-encoded so arrays, objects, numbers, and booleans keep their schema type. Values are single-quoted only when required.
- @param node {schema.Node} Schema node typing the value.
- @param value {Any} Value to render.
- @return {str} Shell-safe argument text.
- @satisfies DES-129

### fn `def _json(value: Any) -> str` `priv` (L323-332)
- @brief Encode one value as a single-line JSON literal.
- @details Newlines and control characters become visible JSON escapes so a value never breaks a structural output line.
- @param value {Any} Value to encode.
- @return {str} JSON text without ASCII escaping.
- @satisfies DES-122 DES-132

### fn `def _require_item(node: schema.Node) -> schema.Node` `priv` (L335-345)
- @brief Return the declared item schema of an array node.
- @param node {schema.Node} Array schema node.
- @return {schema.Node} Declared item schema.
- @throws {schema.SchemaError} When the array declares no item schema.
- @satisfies DES-123

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`PRINT_ROOT`|var|pub|21||
|`INFO_ROOT`|var|pub|23||
|`render_print`|fn|pub|33-45|def render_print(config: dict[str, Any], path_text: str |...|
|`build_print`|fn|pub|48-66|def build_print(config: dict[str, Any], path_text: str | ...|
|`render_info`|fn|pub|69-79|def render_info(path_text: str | None = None) -> str|
|`build_info`|fn|pub|82-98|def build_info(path_text: str | None = None) -> Node|
|`_print_section`|fn|priv|101-122|def _print_section(node: schema.Node, tokens: tuple[str, ...|
|`_print_child`|fn|priv|125-136|def _print_child(node: schema.Node, tokens: tuple[str, .....|
|`_print_leaf`|fn|priv|139-163|def _print_leaf(node: schema.Node, tokens: tuple[str, ......|
|`_print_array`|fn|priv|166-187|def _print_array(node: schema.Node, label: str, display: ...|
|`_info_section`|fn|priv|190-203|def _info_section(node: schema.Node, tokens: tuple[str, ....|
|`_info_child`|fn|priv|206-216|def _info_child(node: schema.Node, tokens: tuple[str, ......|
|`_info_leaf`|fn|priv|219-259|def _info_leaf(node: schema.Node, tokens: tuple[str, ...]...|
|`_selection_rows`|fn|priv|262-275|def _selection_rows(node: schema.Node, current: Any) -> l...|
|`_allowed_rows`|fn|priv|278-292|def _allowed_rows(node: schema.Node, default: Any) -> lis...|
|`_type_text`|fn|priv|295-304|def _type_text(node: schema.Node) -> str|
|`_argument`|fn|priv|307-320|def _argument(node: schema.Node, value: Any) -> str|
|`_json`|fn|priv|323-332|def _json(value: Any) -> str|
|`_require_item`|fn|priv|335-345|def _require_item(node: schema.Node) -> schema.Node|


---

# core.py | Python | 762L | 37 symbols | 16 imports | 58 comments
> Path: `src/cli_skills/core.py`

## Imports
```
from __future__ import annotations
import json
import re
import subprocess  # nosec B404
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen
from . import __version__, configops, configview, pushover, schema
from .installer import install_status_rows, uninstall_enabled
from .render import render_table
from .settings import load_config, save_config
from .show import build_show
from .targets import TARGETS, resolve_target
```

## Definitions

- var `PYPI_ENDPOINT = "https://pypi.org/pypi/cli-skills/json"` (L24)
- @brief PyPI JSON API endpoint for the newest published version.
- @satisfies REQ-002
- var `ENDPOINT = "https://api.github.com/repos/Ogekuri/CLI-Skills/releases/latest"` (L25)
- var `INSTALL_STATUS_HEADERS = ("Type", "Name", "CLI", "Enabled", "Installed")` (L30)
- @brief Column headers of the `install` installation summary table.
- @details Rendered under the `Installation Status` title with one row per
manifest skill and enabled CLI.
- @satisfies DES-200
- var `UPGRADE = ["uv", "tool", "install", "cli-skills@latest", "--upgrade"]` (L39)
- @brief Standard upgrade argv upgrading to the newest PyPI release without force.
- @details Executed for `--upgrade`; the explicit `@latest` specifier prevents
uv from treating any installed release as satisfying the package
requirement, and the `--upgrade` option allows the resolver to
replace the installed distribution. An unpinned `cli-skills`
argument reports the installed release as already installed and
leaves it unchanged.
- @satisfies REQ-010
- var `UPGRADE_FORCE = ["uv", "tool", "install", "cli-skills", "--force", "--reinstall", "--refresh"]` (L44)
- @brief Forced-upgrade argv forcing download and complete reinstallation from PyPI.
- @details Executed for `--upgrade --force`; appends the uv tool install
reinstallation options `--force --reinstall --refresh`.
- @satisfies DES-103 REQ-067
- var `GITHUB_GIT_URL = "git+https://github.com/Ogekuri/CLI-Skills.git"` (L49)
- @brief Git source of the GitHub release upgrade.
- @details Append `@<tag>` to pin the download to one release tag; the
unpinned form resolves the repository default branch only.
- @satisfies DES-082 REQ-063
### fn `def _develop_argv(force: bool, revision: str | None = None) -> list[str]` `priv` (L52-67)
- @brief Build the GitHub upgrade argv, optionally pinned to one release tag.
- @details `revision` is the raw release tag such as `v0.10.3`; `None` selects the unpinned git source. `force` appends the uv reinstallation options before `--from`.
- @param force {bool} When `True`, append `--force --reinstall --refresh`.
- @param revision {str | None} Raw release tag pinning the git source.
- @return {list[str]} Upgrade argv for `uv tool install`.
- @satisfies DES-082 DES-103 REQ-063 REQ-067 REQ-068
- @post The returned source is `GITHUB_GIT_URL` or `GITHUB_GIT_URL@<revision>`.

- var `UPGRADE_DEVELOP = _develop_argv(False)` (L74)
- @brief Upgrade command argv installing the latest tagged GitHub release via git.
- @details Fallback form used when the latest release tag cannot be resolved;
resolves the repository default branch instead.
- @satisfies REQ-063
- var `UPGRADE_DEVELOP_FORCE = _develop_argv(True)` (L79)
- @brief Forced-upgrade argv forcing download and complete reinstallation from GitHub.
- @details Fallback form used when the latest release tag cannot be resolved;
appends the reinstallation options before `--from`.
- @satisfies DES-103 REQ-068
- var `UNINSTALL = ["uv", "tool", "uninstall", "cli-skills"]` (L80)
- var `SKILLS_INSTALL = ["cli-skills", "install"]` (L81)
- var `HELP = f"""Usage: cli-skills [command] [options] ({__version__})` (L96)
- @brief Common left-justified width of the `--ver` and `--version` report labels.
- @details Width of the longest label `Current Installed` (17 characters) plus
one separator space, so the `:` delimiters and version values align
vertically across the three report lines.
- @satisfies REQ-070
- var `CONFIG_COMMANDS = ("--print", "--info", "--print-raw", "--get", "--set", "--unset")` (L131)
- @brief Configuration commands dispatched through the shared schema.
- @details Order defines the dispatch set only; the help template owns the
documented order.
- @satisfies DES-105 DES-106 DES-130
### fn `def cache_path() -> Path` (L134-135)

### fn `def _human(timestamp: float | None) -> str | None` `priv` (L138-139)

### fn `def _version(value: str) -> tuple[int, int, int]` `priv` (L142-146)

### fn `def _http_json(url: str, accept: str) -> dict` `priv` (L149-164)
- @brief Perform one HTTP GET and parse the JSON response body.
- @details Sends a `cli-skills` User-Agent with the caller-supplied Accept header and enforces the hardcoded 2-second timeout. Network and protocol errors propagate to the caller.
- @param url {str} Absolute HTTP/HTTPS endpoint URL.
- @param accept {str} HTTP Accept header value.
- @return {Dict} Decoded top-level JSON object.
- @throws {OSError} On transport or HTTP errors, including 429 and 503.
- @throws {ValueError} When the response body is not valid JSON.
- @satisfies CTN-006 REQ-002 REQ-061

### fn `def fetch_pypi_latest() -> str` (L167-182)
- @brief Fetch the newest published version from the PyPI JSON API.
- @details Requests `PYPI_ENDPOINT`, reads `info.version`, and returns it trimmed. Any transport, HTTP, or payload-shape failure raises.
- @return {str} Newest PyPI version string.
- @throws {OSError} On transport or HTTP errors, including 429 and 503.
- @throws {ValueError} When the payload is not valid JSON or omits a non-empty string `info.version`.
- @throws {KeyError} When the payload omits `info.version`.
- @satisfies REQ-002 REQ-003 REQ-059

### fn `def _github_tag() -> str` `priv` (L185-200)
- @brief Fetch the raw `tag_name` of the newest GitHub release.
- @details Returns the tag exactly as published, so callers that need a git revision keep the `v` prefix required by the repository tag convention.
- @return {str} Raw release tag such as `v0.10.3`.
- @throws {OSError} On transport or HTTP errors, including 429 and 503.
- @throws {ValueError} When the payload omits or holds an empty `tag_name`.
- @throws {KeyError} When the payload omits `tag_name`.
- @satisfies REQ-061 REQ-062

### fn `def fetch_github_latest() -> str` (L203-221)
- @brief Fetch the newest GitHub release version in `x.y.z` form.
- @details Requests `ENDPOINT`, reads `tag_name`, and strips an optional `v` prefix. The returned release is the newest tagged GitHub release regardless of its source branch; `--upgrade --dev` pins its git source to the same tag through `_latest_release_ref`.
- @return {str} Newest GitHub release version as `x.y.z`.
- @throws {OSError} On transport or HTTP errors, including 429 and 503.
- @throws {ValueError} When the payload omits or holds an invalid `tag_name`.
- @throws {KeyError} When the payload omits `tag_name`.
- @satisfies REQ-061 REQ-062 REQ-063

### fn `def _failure_reason(exc: Exception) -> str` `priv` (L224-245)
- @brief Normalize one release-fetch failure to a concise reason string.
- @details For `HTTPError`, decodes the error body as JSON and surfaces the API `message` field prefixed with `HTTP <code>`; this exposes GitHub rate-limit causes such as `API rate limit exceeded` that arrive with HTTP 404. Body decode failures fall back to `HTTP <code>`; non-HTTP errors return `str(exc)`. Complexity O(B) where B is the error-body byte length.
- @param exc {Exception} Failure raised by `_http_json` or its callers.
- @return {str} Human-readable reason identifying the actual error cause.
- @satisfies REQ-066

### fn `def _latest_release_ref() -> str | None` `priv` (L248-266)
- @brief Resolve the git revision of the latest GitHub release.
- @details Returns the raw release tag for the `--upgrade --dev` git source. Fetch failures print a stderr warning and yield `None`, so the upgrade falls back to the unpinned source instead of installing an unresolved revision.
- @return {str | None} Raw release tag such as `v0.10.3`; `None` on failure.
- @note Never raises; failures are reported on stderr.
- @satisfies DES-082 REQ-062 REQ-066

### fn `def _report_line(label: str, value: str) -> str` `priv` (L269-281)
- @brief Format one aligned `--ver`/`--version` report line.
- @details Left-justifies `label` to `_REPORT_LABEL_WIDTH` characters and appends `: ` plus the value, so the `:` delimiters and version values align vertically across the three report lines.
- @param label {str} Report label: `Current Installed`, `Latest @ PyPI`, or `Latest @ GitHub`.
- @param value {str} Rendered version or failure value.
- @return {str} Aligned report line without trailing newline.
- @satisfies REQ-006 REQ-060 REQ-061 REQ-070

### fn `def check_version(force: bool = False) -> None` (L284-343)
- @brief Run the cached automatic release check against PyPI.
- @details Skips while the cached idle-time is valid unless `force` is set; otherwise fetches the newest PyPI version via `fetch_pypi_latest`, compares it with `__version__`, prints a bright-green available-versus-installed message when a newer version exists, prints no message for a negative outcome, and a bright-red message for a failed check, records last-success timestamps on success only, and writes the cache with a 3600-second (positive) or 86400-second (negative or failed) expiration.
- @param force {bool} Bypass the cached idle-time and perform the request.
- @return {None}
- @note Cache read/write and network failures are reported to stderr and do not raise.
- @satisfies REQ-001 REQ-002 REQ-003 REQ-004 REQ-005 REQ-016 REQ-017 REQ-018 REQ-019 REQ-020 REQ-021 REQ-022 REQ-023 REQ-059 REQ-077 CTN-006 CTN-007 CTN-008 DES-009 DES-010 DES-011 DES-012 DES-013

### fn `def _manage(command: list[str]) -> int` `priv` (L346-354)

### fn `def _post_upgrade_install(home: Path | None = None) -> int` `priv` (L357-379)
- @brief Install bundled resources through `cli-skills install` after a successful upgrade.
- @details Loads the user configuration and, when at least one CLI is enabled, spawns `cli-skills install` as a child process so the freshly upgraded package synchronizes its bundled skills into every enabled CLI. Skips the child process when the enabled configuration is empty. The child reads the upgraded package resources, not the running process ones. The child inherits stdout, so its per-CLI count and installed-name report surfaces as visible `--upgrade` output.
- @param home {Path | None} Optional home-directory override used only for the configuration read; the child process inherits the real environment.
- @return {int} 0 when no CLI is enabled; otherwise the `cli-skills install` exit code (1 on spawn or installation failure).
- @throws {OSError} When reading the configuration file fails.
- @satisfies REQ-043 REQ-044 REQ-046 REQ-058

### fn `def _run_upgrade(command: list[str]) -> int` `priv` (L382-400)
- @brief Execute one upgrade command and chain the post-upgrade install.
- @details Delegates to `_manage` and, on a zero exit code under Linux, chains `_post_upgrade_install` so the freshly upgraded package installs bundled resources into every enabled CLI. Used by the PyPI `--upgrade` form (with or without `--force`) and the GitHub `--upgrade --dev` form (with or without `--force`).
- @param command {list[str]} Upgrade command argv executed on Linux and printed as the manual command on other operating systems.
- @return {int} Upgrade exit code, or the chained `cli-skills install` exit code when the chained install executes.
- @satisfies REQ-010 REQ-011 REQ-012 REQ-043 REQ-044 REQ-045 REQ-046 REQ-063 REQ-067 REQ-068 REQ-069

### fn `def _unsupported(name: str) -> str` `priv` (L403-412)
- @brief Build an unsupported-CLI diagnostic message.
- @details Lists the canonical CLI names accepted by the adapter registry in alphabetical order.
- @param name {str} Unsupported CLI name from the command line.
- @return {str} Human-readable diagnostic message.
- @satisfies REQ-026 DES-092

### fn `def _enable(name: str, home: Path | None = None) -> int` `priv` (L415-438)
- @brief Enable resource installation for one supported CLI.
- @details Resolves the CLI adapter, loads the user configuration, appends the canonical CLI name when absent, and persists the configuration. Re-enabling an enabled CLI leaves configuration unchanged.
- @param name {str} CLI name from the command line.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code: 0 on success; 2 for an unsupported CLI.
- @throws {OSError} When saving the configuration file fails.
- @satisfies REQ-024 REQ-026 REQ-027 REQ-028 DES-131

### fn `def _disable(name: str, home: Path | None = None) -> int` `priv` (L441-465)
- @brief Disable resource installation for one supported CLI.
- @details Resolves the CLI adapter, loads the user configuration, removes the canonical CLI name when present, and persists the configuration. Disabling an already disabled CLI is a successful no-op.
- @param name {str} CLI name from the command line.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code: 0 on success; 2 for an unsupported CLI.
- @throws {OSError} When saving the configuration file fails.
- @satisfies REQ-025 REQ-026 REQ-027 REQ-028 DES-131

### fn `def _install(home: Path | None = None, debug_overlay: bool = False) -> int` `priv` (L468-493)
- @brief Install bundled resources for all enabled CLIs.
- @details Delegates installation and outcome-row building to `install_status_rows`, prints the `Installation Status` table with one row per manifest skill and enabled CLI, prints an informational message when no CLI is enabled, and reports collected failures on the error stream. The debug-overlay mode appends each packaged `DEBUG.md` to the installed `SKILL.md`.
- @param home {Path | None} Optional home-directory override.
- @param debug_overlay {bool} When `True`, install with the packaged `DEBUG.md` appended to the installed `SKILL.md`.
- @return {int} Exit code: 0 when no failure occurs; 1 when any failure occurs.
- @satisfies REQ-029 REQ-030 REQ-031 REQ-032 REQ-057 REQ-080 REQ-081 DES-200

### fn `def _uninstall(home: Path | None = None) -> int` `priv` (L496-515)
- @brief Remove installed bundled resources for all enabled CLIs.
- @details Delegates uninstallation to `uninstall_enabled`, prints per-CLI removed skill counts, prints an informational message when no CLI is enabled, and reports collected failures.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code: 0 when no failure occurs; 1 when any failure occurs.
- @satisfies REQ-047 REQ-054 REQ-055 REQ-056

### fn `def _show(home: Path | None = None) -> int` `priv` (L518-528)
- @brief Print packaged resources, CLI configuration, and installation status.
- @details Delegates report rendering to `build_show` and prints the result.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code 0 after printing the report.
- @throws {OSError} When bundled resources or the configuration cannot be read.
- @satisfies REQ-037 REQ-038 REQ-039 REQ-042

### fn `def _upgrade_command(options: list[str], revision: str | None = None) -> list[str] | None` `priv` (L531-556)
- @brief Resolve the upgrade argv for the options following `--upgrade`.
- @details Accepts any order of the auxiliary options `--dev`, `--develop`, and `--force`; returns `None` for unknown options, duplicate options, and the redundant `--dev` plus `--develop` combination. `--force` selects the `--force --reinstall --refresh` reinstallation argv; `--dev` or `--develop` selects the GitHub `--from` argv, pinned to `revision` when supplied. Complexity O(n) where n is the option count.
- @param options {list[str]} Option tokens following `--upgrade`; empty for the plain `--upgrade` form.
- @param revision {str | None} Raw latest-release tag pinning the GitHub source; `None` leaves the source unpinned.
- @return {list[str]} Matching upgrade argv; `None` when the options are invalid.
- @satisfies DES-082 DES-103 REQ-010 REQ-063 REQ-067 REQ-068

### fn `def _configure(args: list[str], home: Path | None = None) -> int` `priv` (L559-619)
- @brief Execute one configuration display or mutation command.
- @details Dispatches `--print`, `--info`, `--print-raw`, `--get`, `--set`, and `--unset` against the canonical schema. Valid output goes to stdout; every diagnostic goes to stderr with exit status 1 and no partial success output. `--print-raw` writes the stored bytes unchanged and never applies tree formatting.
- @param args {list[str]} Command token followed by its canonical path and value.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code: 0 on success; 1 on any configuration failure.
- @satisfies DES-105 DES-106 DES-111 DES-115 DES-116 DES-117 DES-130

### fn `def _pushover(args: list[str], home: Path | None = None) -> int` `priv` (L622-649)
- @brief Dispatch the `pushover` notification command.
- @details Validates positional arguments locally before loading credentials and performing a single Pushover HTTPS POST. Usage and argument errors write to stderr with exit code 2; configuration, credential, HTTP, API, and transport errors write to stderr with exit code 1.
- @param args {list[str]} Positional arguments following `pushover`.
- @param home {Path | None} Optional home-directory override.
- @return {int} Exit code: 0 on success; 1 on config/delivery failure; 2 on usage error.
- @satisfies REQ-083 REQ-085 REQ-086 REQ-087 REQ-088 REQ-089

### fn `def main(argv: list[str] | None = None) -> int` (L652-762)
- @brief Run the automatic release check and dispatch one CLI command.
- @details Executes `check_version` before argument parsing (forced by `--ver` or `--version`), then routes to help, version, management, enable/disable, install, uninstall, show, configuration, or `pushover` handlers. Configuration commands dispatch through `_configure` against the canonical schema. The `install` command accepts the `--enable-skills-debug` option, which installs the packaged `DEBUG.md` appended to the installed `SKILL.md`; without the option `DEBUG.md` files are excluded. The `--upgrade` branch, for any accepted `--dev`/`--develop`/`--force` combination, pins the GitHub git source to the latest release tag resolved by `_latest_release_ref` and chains `cli-skills install` after a successful Linux upgrade when the enabled configuration is non-empty and returns the chained exit code. The `--ver` and `--version` branch prints the installed, PyPI, and GitHub versions on the aligned `Current Installed`, `Latest @ PyPI`, and `Latest @ GitHub` lines built by `_report_line`, printing `unavailable (<reason>)` and `unknown (<reason>)` values when the PyPI or GitHub request fails.
- @param argv {list[str] | None} Command-line arguments; defaults to `sys.argv[1:]`.
- @return {int} Process exit code: 0 on success; 1 on upgrade or install failure; 2 on usage errors.
- @satisfies REQ-006 REQ-007 REQ-008 REQ-009 REQ-010 REQ-011 REQ-012 REQ-013 REQ-014 REQ-015 REQ-024 REQ-025 REQ-026 REQ-029 REQ-030 REQ-031 REQ-032 REQ-034 REQ-037 REQ-042 REQ-043 REQ-044 REQ-045 REQ-046 REQ-047 REQ-054 REQ-055 REQ-056 REQ-057 REQ-058 REQ-059 REQ-060 REQ-061 REQ-062 REQ-063 REQ-064 REQ-065 REQ-066 REQ-067 REQ-068 REQ-069 REQ-070 REQ-071 REQ-078 REQ-079 REQ-080 REQ-081 REQ-083 REQ-084 REQ-085 REQ-086 REQ-087 REQ-088 REQ-089 DES-089 DES-103 DES-105 DES-106 DES-130

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`PYPI_ENDPOINT`|var|pub|24||
|`ENDPOINT`|var|pub|25||
|`INSTALL_STATUS_HEADERS`|var|pub|30||
|`UPGRADE`|var|pub|39||
|`UPGRADE_FORCE`|var|pub|44||
|`GITHUB_GIT_URL`|var|pub|49||
|`_develop_argv`|fn|priv|52-67|def _develop_argv(force: bool, revision: str | None = Non...|
|`UPGRADE_DEVELOP`|var|pub|74||
|`UPGRADE_DEVELOP_FORCE`|var|pub|79||
|`UNINSTALL`|var|pub|80||
|`SKILLS_INSTALL`|var|pub|81||
|`HELP`|var|pub|96||
|`CONFIG_COMMANDS`|var|pub|131||
|`cache_path`|fn|pub|134-135|def cache_path() -> Path|
|`_human`|fn|priv|138-139|def _human(timestamp: float | None) -> str | None|
|`_version`|fn|priv|142-146|def _version(value: str) -> tuple[int, int, int]|
|`_http_json`|fn|priv|149-164|def _http_json(url: str, accept: str) -> dict|
|`fetch_pypi_latest`|fn|pub|167-182|def fetch_pypi_latest() -> str|
|`_github_tag`|fn|priv|185-200|def _github_tag() -> str|
|`fetch_github_latest`|fn|pub|203-221|def fetch_github_latest() -> str|
|`_failure_reason`|fn|priv|224-245|def _failure_reason(exc: Exception) -> str|
|`_latest_release_ref`|fn|priv|248-266|def _latest_release_ref() -> str | None|
|`_report_line`|fn|priv|269-281|def _report_line(label: str, value: str) -> str|
|`check_version`|fn|pub|284-343|def check_version(force: bool = False) -> None|
|`_manage`|fn|priv|346-354|def _manage(command: list[str]) -> int|
|`_post_upgrade_install`|fn|priv|357-379|def _post_upgrade_install(home: Path | None = None) -> int|
|`_run_upgrade`|fn|priv|382-400|def _run_upgrade(command: list[str]) -> int|
|`_unsupported`|fn|priv|403-412|def _unsupported(name: str) -> str|
|`_enable`|fn|priv|415-438|def _enable(name: str, home: Path | None = None) -> int|
|`_disable`|fn|priv|441-465|def _disable(name: str, home: Path | None = None) -> int|
|`_install`|fn|priv|468-493|def _install(home: Path | None = None, debug_overlay: boo...|
|`_uninstall`|fn|priv|496-515|def _uninstall(home: Path | None = None) -> int|
|`_show`|fn|priv|518-528|def _show(home: Path | None = None) -> int|
|`_upgrade_command`|fn|priv|531-556|def _upgrade_command(options: list[str], revision: str | ...|
|`_configure`|fn|priv|559-619|def _configure(args: list[str], home: Path | None = None)...|
|`_pushover`|fn|priv|622-649|def _pushover(args: list[str], home: Path | None = None) ...|
|`main`|fn|pub|652-762|def main(argv: list[str] | None = None) -> int|


---

# installer.py | Python | 240L | 8 symbols | 7 imports | 14 comments
> Path: `src/cli_skills/installer.py`
- @brief Orchestrate skill installation for enabled CLI targets.
- @details Builds the bundled resource catalog, resolves manifest skill
directories, invokes the configured CLI adapters, and aggregates
per-CLI outcomes for installation and uninstallation. Rejects a
non-canonical skill support layout or invalid skill frontmatter
through the catalog builder.
- @satisfies PRJ-009 PRJ-011 REQ-029 REQ-030 REQ-032 REQ-035 REQ-047 REQ-048 REQ-051 REQ-052 REQ-053 REQ-056 REQ-080 REQ-081 DES-055 DES-062 DES-064 DES-073 DES-222

## Imports
```
from __future__ import annotations
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from .catalog import (
from .settings import load_config
from .targets import CliTarget, resolve_target
```

## Definitions

### class `class InstallError(RuntimeError)` : RuntimeError (L28-34)
- @brief Signal a manifest or packaged-resource installation failure.
- @details Raised when a manifest-listed source path is missing, duplicated, or otherwise not installable.
- @satisfies REQ-035

### class `class InstallSummary` `@dataclass(frozen=True)` (L38-51)
- @brief Summarize one CLI installation result.
- @details Carries the canonical CLI name, installed skill count, and sorted installed skill directory names returned by `install_target`.
- @satisfies REQ-029

### class `class UninstallSummary` `@dataclass(frozen=True)` (L55-66)
- @brief Summarize one CLI uninstallation result.
- @details Carries the canonical CLI name and processed manifest skill directory count. Missing destinations count as removed.
- @satisfies REQ-054

### fn `def _skill_directories(resources_root: Path, entries: Iterable[dict[str, str]],) -> list[Path]` `priv` (L69-96)
- @brief Resolve manifest skill entries to packaged skill directories.
- @details Validates each entry file path, deduplicates by directory name, and returns directories sorted by name.
- @param resources_root {Path} Resources root directory.
- @param entries {Iterable[dict[str, str]]} Manifest skill entries.
- @return {list[Path]} Sorted unique skill directories.
- @throws {InstallError} When a manifest-listed skill file or directory is missing.
- @satisfies DES-055 DES-062 REQ-035

### fn `def install_target(target: CliTarget, catalog: dict[str, list[dict[str, str]]], resources_root: Path = RESOURCES_ROOT, home: Path | None = None, debug_overlay: bool = False,) -> InstallSummary` (L99-128)
- @brief Install manifest skills for one CLI target.
- @details Resolves manifest skill directories and delegates skill-tree synchronization to the adapter, selecting the debug-overlay installation mode.
- @param target {CliTarget} CLI adapter to install.
- @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
- @param resources_root {Path} Resources root directory.
- @param home {Path | None} Optional home-directory override.
- @param debug_overlay {bool} When `True`, append each packaged `DEBUG.md` to the installed `SKILL.md`; when `False`, exclude `DEBUG.md`.
- @return {InstallSummary} Installed skill count and names.
- @throws {InstallError} When a manifest-listed source path is missing.
- @throws {OSError} When copying, pruning, or directory creation fails.
- @satisfies REQ-029 REQ-080 REQ-081 DES-055 DES-056 DES-057 DES-062

### fn `def install_status_rows(home: Path | None = None, debug_overlay: bool = False,) -> tuple[list[tuple[str, str, str, str, str]], list[str]]` (L131-177)
- @brief Install bundled resources for every enabled CLI and build outcome rows.
- @details Loads user configuration and builds the resource catalog once. Installs every manifest skill into each enabled CLI and emits one outcome row per manifest skill and enabled CLI pair, in manifest skill order grouped per enabled CLI configuration order. Rows use the `(type, name, cli, enabled, installed)` shape with fixed `Skill` type and `yes` enabled values and an installed value of `OK` on success or `FAILED` when the CLI installation raises. A failing CLI marks its rows `FAILED` while remaining CLI processing continues. A catalog build failure yields no rows and one `catalog:` diagnostic.
- @param home {Path | None} Optional home-directory override.
- @param debug_overlay {bool} When `True`, install with the packaged `DEBUG.md` appended to the installed `SKILL.md`.
- @return {tuple[list[tuple[str, str, str, str, str]], list[str]]} Outcome rows and failure diagnostics; both empty when no CLI is enabled.
- @satisfies REQ-029 REQ-030 REQ-031 REQ-032 REQ-057 REQ-080 REQ-081 DES-064 DES-073 DES-222

### fn `def uninstall_target(target: CliTarget, catalog: dict[str, list[dict[str, str]]], resources_root: Path = RESOURCES_ROOT, home: Path | None = None,) -> UninstallSummary` (L180-206)
- @brief Remove manifest skills for one CLI target.
- @details Resolves manifest skill directory names and delegates deletion to the adapter removal method. Missing destinations count as removed. Destination entries outside manifest skill names are preserved.
- @param target {CliTarget} CLI adapter to clean.
- @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
- @param resources_root {Path} Resources root directory.
- @param home {Path | None} Optional home-directory override.
- @return {UninstallSummary} Removed skill count.
- @throws {InstallError} When a manifest-listed source path is missing.
- @throws {OSError} When destination deletion fails.
- @satisfies REQ-047 REQ-048 REQ-051 REQ-052

### fn `def uninstall_enabled(home: Path | None = None,) -> tuple[list[UninstallSummary], list[str]]` (L209-240)
- @brief Remove installed bundled resources for every enabled CLI.
- @details Loads user configuration and builds the resource catalog once. Processes each enabled CLI independently and collects failures without stopping remaining CLI processing.
- @param home {Path | None} Optional home-directory override.
- @return {tuple[list[UninstallSummary], list[str]]} Uninstallation summaries and failure diagnostics; both empty when no CLI is enabled.
- @satisfies REQ-047 REQ-053 REQ-056 DES-222

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`InstallError`|class|pub|28-34|class InstallError(RuntimeError)|
|`InstallSummary`|class|pub|38-51|class InstallSummary|
|`UninstallSummary`|class|pub|55-66|class UninstallSummary|
|`_skill_directories`|fn|priv|69-96|def _skill_directories(resources_root: Path, entries: Ite...|
|`install_target`|fn|pub|99-128|def install_target(target: CliTarget, catalog: dict[str, ...|
|`install_status_rows`|fn|pub|131-177|def install_status_rows(home: Path | None = None, debug_o...|
|`uninstall_target`|fn|pub|180-206|def uninstall_target(target: CliTarget, catalog: dict[str...|
|`uninstall_enabled`|fn|pub|209-240|def uninstall_enabled(home: Path | None = None,) -> tuple...|


---

# pushover.py | Python | 371L | 21 symbols | 9 imports | 33 comments
> Path: `src/cli_skills/pushover.py`
- @brief Standard-library Pushover Message API client and local request validation.
- @details Implements local CLI argument validation, strict credential loading
from the canonical user configuration, form-urlencoded HTTPS `POST`
delivery to `https://api.pushover.net/1/messages.json` using Python
standard-library `urllib` modules only, Emergency priority (`2`)
`retry`/`expire` parameters, and secret-safe error reporting without
automatic retries.
- @satisfies DES-228 DES-229 REQ-083 REQ-085 REQ-086 REQ-087 REQ-088 REQ-089

## Imports
```
from __future__ import annotations
import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from . import __version__, schema, settings
```

## Definitions

- var `PUSHOVER_ENDPOINT = "https://api.pushover.net/1/messages.json"` (L27)
- @brief Official Pushover Messages API HTTPS endpoint.
- @satisfies DES-229
- var `PUSHOVER_TIMEOUT = 10` (L31)
- @brief Hardcoded Pushover HTTP request timeout in seconds.
- @satisfies DES-229
- var `TITLE_MAX_LENGTH = 250` (L35)
- @brief Maximum Pushover title length in characters per API specification.
- @satisfies REQ-085
- var `MESSAGE_MAX_LENGTH = 1024` (L39)
- @brief Maximum Pushover message length in characters per API specification.
- @satisfies REQ-085
- var `PRIORITY_MIN = -2` (L43)
- @brief Minimum allowed Pushover priority level.
- @satisfies REQ-085
- var `PRIORITY_MAX = 2` (L47)
- @brief Maximum allowed Pushover priority level.
- @satisfies REQ-085
- var `EMERGENCY_PRIORITY = 2` (L51)
- @brief Pushover Emergency priority level requiring `retry` and `expire`.
- @satisfies REQ-087
- var `EMERGENCY_RETRY = 60` (L55)
- @brief Default retry interval in seconds for Emergency priority (`>= 30`).
- @satisfies REQ-087
- var `EMERGENCY_EXPIRE = 1800` (L59)
- @brief Default expiration window in seconds for Emergency priority (`<= 10800`).
- @satisfies REQ-087
- var `USAGE = "Usage: cli-skills pushover <title> <message> [<priority>]"` (L63)
- @brief Usage string emitted on invalid `pushover` argument count.
- @satisfies REQ-085
### class `class PushoverUsageError(ValueError)` : ValueError (L69-75)
- @brief Strict ASCII decimal integer pattern for CLI priority parsing.
- @brief Signal invalid `pushover` CLI arguments before any I/O or HTTP call.
- @details Converted by the CLI dispatcher into a stderr diagnostic with exit code 2.
- @satisfies REQ-085

### class `class PushoverError(RuntimeError)` : RuntimeError (L78-84)
- @brief Signal invalid `pushover` CLI arguments before any I/O or HTTP call.
- @brief Signal configuration, credential, transport, HTTP, or API errors.
- @details Converted by the CLI dispatcher into a stderr diagnostic with exit
code 2.
- @details Converted by the CLI dispatcher into a stderr diagnostic with exit code 1. Messages never contain `pushover-token` or `pushover-user`.
- @satisfies REQ-085
- @satisfies REQ-086 REQ-089

### class `class PushoverResult` `@dataclass(frozen=True)` (L88-97)
- @brief Structured confirmation returned by a successful Pushover delivery.
- @param request {str} Pushover API `request` identifier.
- @param receipt {str | None} Emergency-priority `receipt` identifier when present.
- @satisfies REQ-087 REQ-088

### fn `def parse_priority(raw: str) -> int` (L100-120)
- @brief Parse and range-check one CLI priority string.
- @details Accepts only strict ASCII decimal integers in `-2..2`, rejecting booleans, floats, words, whitespace padding, and out-of-range values. Complexity: O(len(raw)). Side effects: none.
- @param raw {str} Raw command-line priority argument.
- @return {int} Validated integer priority in `-2..2`.
- @throws {PushoverUsageError} When `raw` is not an integer in `-2..2`.
- @satisfies REQ-085

### fn `def parse_args(args: list[str]) -> tuple[str, str, int | None]` (L123-151)
- @brief Validate positional arguments of the `pushover` command locally.
- @details Enforces arity (2 or 3 positional arguments), non-blank `title` (1..250 chars), non-blank `message` (1..1024 chars), and optional strict integer `priority` in `-2..2`. Complexity: O(len(title) + len(message)). Side effects: none.
- @param args {list[str]} Positional arguments following `pushover`.
- @return {tuple[str, str, int | None]} Validated `(title, message, explicit_priority)`.
- @throws {PushoverUsageError} When arity, title, message, or priority is invalid.
- @satisfies REQ-083 REQ-085

### fn `def load_credentials(home: Path | None = None) -> tuple[str, str, int]` (L154-200)
- @brief Load and strictly validate Pushover settings from user configuration.
- @details Reads `$HOME/.config/cli-skills/config.json` without creating a missing file. Existing files MUST be valid JSON conforming to the canonical schema. Rejects empty or whitespace-only `pushover-token` or `pushover-user` with setup commands in the error message. Complexity: O(file size). Side effects: reads configuration file.
- @param home {Path | None} Optional home-directory override.
- @return {tuple[str, str, int]} Validated `(token, user, default_priority)`.
- @throws {PushoverError} When configuration is invalid or credentials are missing.
- @satisfies REQ-086

### fn `def build_payload(token: str, user: str, title: str, message: str, priority: int,) -> dict[str, str]` (L203-233)
- @brief Build the Pushover Messages API form-urlencoded field dictionary.
- @details Encodes `priority` as a decimal string and automatically attaches `retry="60"` and `expire="1800"` when `priority == 2` (Emergency). Complexity: O(1). Side effects: none.
- @param token {str} Pushover application API token.
- @param user {str} Pushover user or group key.
- @param title {str} Notification title (1..250 chars).
- @param message {str} Notification body (1..1024 chars).
- @param priority {int} Effective priority in `-2..2`.
- @return {dict[str, str]} Form fields ready for `urllib.parse.urlencode`.
- @satisfies DES-229 REQ-083 REQ-087

### fn `def _redact(text: str, secrets: tuple[str, ...]) -> str` `priv` (L236-248)
- @brief Replace any occurrence of sensitive credential values in diagnostic text.
- @param text {str} Diagnostic message candidate.
- @param secrets {tuple[str, ...]} Secret strings to redact.
- @return {str} Sanitized diagnostic text.
- @satisfies REQ-089

### fn `def _extract_api_errors(body: bytes) -> list[str]` `priv` (L251-267)
- @brief Extract string items from a Pushover JSON error payload when present.
- @param body {bytes} Raw HTTP response body bytes.
- @return {list[str]} Extracted error strings, or empty list when unavailable.
- @satisfies REQ-089

### fn `def send_notification(token: str, user: str, title: str, message: str, priority: int,) -> PushoverResult` (L270-347)
- @brief Send one Pushover notification over HTTPS using Python stdlib `urllib`.
- @details Issues a single `POST` request to `PUSHOVER_ENDPOINT` with `application/x-www-form-urlencoded; charset=utf-8`, `Accept: application/json`, `User-Agent: cli-skills/<version>`, and a 10-second timeout. Performs no automatic retries on any error and redacts `token` and `user` from all raised diagnostics. Complexity: O(payload size). Side effects: performs one HTTPS POST.
- @param token {str} Pushover application API token.
- @param user {str} Pushover user or group key.
- @param title {str} Notification title (1..250 chars).
- @param message {str} Notification message (1..1024 chars).
- @param priority {int} Effective priority in `-2..2`.
- @return {PushoverResult} API confirmation containing `request` and optional `receipt`.
- @throws {PushoverError} On HTTP errors, non-1 `status`, malformed JSON, timeout, or network failure.
- @satisfies DES-228 DES-229 REQ-087 REQ-088 REQ-089

### fn `def send_from_config(title: str, message: str, explicit_priority: int | None = None, home: Path | None = None,) -> PushoverResult` (L350-371)
- @brief Load Pushover credentials from config and deliver one notification.
- @details Uses `Global:pushover-priority` unless `explicit_priority` is given. Complexity: O(file size + payload size). Side effects: reads config and performs one HTTPS POST.
- @param title {str} Validated notification title.
- @param message {str} Validated notification message.
- @param explicit_priority {int | None} Optional CLI priority overriding config.
- @param home {Path | None} Optional home-directory override.
- @return {PushoverResult} API confirmation containing `request` and optional `receipt`.
- @throws {PushoverError} When config is invalid, credentials are missing, or delivery fails.
- @satisfies DES-228 DES-229 REQ-083 REQ-086 REQ-087 REQ-088 REQ-089

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`PUSHOVER_ENDPOINT`|var|pub|27||
|`PUSHOVER_TIMEOUT`|var|pub|31||
|`TITLE_MAX_LENGTH`|var|pub|35||
|`MESSAGE_MAX_LENGTH`|var|pub|39||
|`PRIORITY_MIN`|var|pub|43||
|`PRIORITY_MAX`|var|pub|47||
|`EMERGENCY_PRIORITY`|var|pub|51||
|`EMERGENCY_RETRY`|var|pub|55||
|`EMERGENCY_EXPIRE`|var|pub|59||
|`USAGE`|var|pub|63||
|`PushoverUsageError`|class|pub|69-75|class PushoverUsageError(ValueError)|
|`PushoverError`|class|pub|78-84|class PushoverError(RuntimeError)|
|`PushoverResult`|class|pub|88-97|class PushoverResult|
|`parse_priority`|fn|pub|100-120|def parse_priority(raw: str) -> int|
|`parse_args`|fn|pub|123-151|def parse_args(args: list[str]) -> tuple[str, str, int | ...|
|`load_credentials`|fn|pub|154-200|def load_credentials(home: Path | None = None) -> tuple[s...|
|`build_payload`|fn|pub|203-233|def build_payload(token: str, user: str, title: str, mess...|
|`_redact`|fn|priv|236-248|def _redact(text: str, secrets: tuple[str, ...]) -> str|
|`_extract_api_errors`|fn|priv|251-267|def _extract_api_errors(body: bytes) -> list[str]|
|`send_notification`|fn|pub|270-347|def send_notification(token: str, user: str, title: str, ...|
|`send_from_config`|fn|pub|350-371|def send_from_config(title: str, message: str, explicit_p...|


---

# render.py | Python | 196L | 13 symbols | 4 imports | 14 comments
> Path: `src/cli_skills/render.py`
- @brief Deterministic tree and table rendering primitives shared by every hierarchical command.
- @details The renderer is data driven: a `Node` tree of real configuration nodes
carries headings, attached detail lines, and real children. Structural
prefixes depend only on real siblings, never on column widths, text
length, or detail counts. Attached detail lines reuse the owning node
continuation prefix and never carry structural markers.
- @satisfies DES-118 DES-119 DES-120 DES-127

## Imports
```
from __future__ import annotations
import unicodedata
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
```

## Definitions

- var `BRANCH = "├── "` (L19)
- @brief Structural marker of a node with a later real sibling.
- var `LAST = "└── "` (L21)
- @brief Structural marker of the final real sibling.
- var `INDENT = "    "` (L23)
- @brief Ancestor segment of a level without later real siblings.
- var `CONTINUE = "│   "` (L25)
- @brief Ancestor segment of a level with later real siblings.
- var `ROOT_DETAIL_INDENT = "    "` (L27)
- @brief Detail indentation below an unconnected display root.
### class `class Node` `@dataclass(frozen=True)` (L31-45)
- @brief One real configuration node with attached details and real children.
- @details `details` holds zero or more single-line logical detail strings such as metadata, commands, and rendered table rows. Details never become tree levels and never receive structural markers.
- @param heading {str} Single-line node heading without any tree marker.
- @param details {tuple[str, ...]} Attached single-line detail strings.
- @param children {tuple[Node, ...]} Real child nodes in canonical order.
- @satisfies DES-118 DES-119

### fn `def render_tree(root: Node) -> str` (L48-65)
- @brief Render one configuration tree exactly as required by the prefix algorithm.
- @details Emits the marker-free root heading, its details under a four-space indent, then every real child through `_emit_node`. Complexity O(N) over emitted lines.
- @param root {Node} Unconnected display root.
- @return {str} Rendered tree text without trailing newline.
- @throws {ValueError} When a heading or detail is not a single physical line.
- @satisfies DES-118 DES-119 DES-127

### fn `def display_width(text: str) -> int` (L68-82)
- @brief Measure the terminal display width of one text value.
- @details Combining marks and format characters count as zero width; East Asian wide and fullwidth characters count as two columns.
- @param text {str} Text to measure.
- @return {int} Display width in terminal columns.
- @satisfies DES-120

### fn `def render_table(headers: Sequence[str], rows: Iterable[Sequence[str]]) -> list[str]` (L85-116)
- @brief Render one rectangular box-drawing table with measured column widths.
- @details Column widths derive from the maximum display width of the header and every cell, with one padding space per side. Rounded corners `╭ ╮ ╰ ╯` and single-line connectors `─ │ ┬ ┴` frame the table, and the header separator is the double line `╞ ═ ╪ ╡`. Cells are never truncated; every row MUST supply exactly one cell per column.
- @param headers {Sequence[str]} Column header labels.
- @param rows {Iterable[Sequence[str]]} Row cell values.
- @return {list[str]} Rendered table lines without prefixes and without newlines.
- @throws {ValueError} When no column is declared, a row has the wrong cell count, or a cell is not a single physical line.
- @satisfies DES-120 DES-121 DES-123 DES-195 DES-196

### fn `def _emit_node(node: Node, ancestors: tuple[bool, ...], is_last: bool, lines: list[str]) -> None` `priv` (L119-140)
- @brief Emit one real node, its attached details, and its real children.
- @details The ancestor tuple records only whether each real ancestor has a later real sibling. Detail lines reuse that prefix plus exactly one own continuation segment and never carry tree markers.
- @param node {Node} Real node to emit.
- @param ancestors {tuple[bool, ...]} Later-sibling flags of real ancestors.
- @param is_last {bool} Whether `node` is the final real sibling.
- @param lines {list[str]} Accumulated output lines.
- @return {None}
- @throws {ValueError} When a heading or detail is not a single physical line.
- @satisfies DES-118 DES-119

### fn `def _border(widths: Sequence[int], left: str, middle: str, right: str, fill: str = "─",) -> str` `priv` (L143-164)
- @brief Build one table border line aligned with the measured column widths.
- @details The fill character repeats per column segment, so the single-line frame and the double-line header separator share one width algorithm.
- @param widths {Sequence[int]} Content width of every column.
- @param left {str} Left border character.
- @param middle {str} Column separator character.
- @param right {str} Right border character.
- @param fill {str} Horizontal segment fill; `─` on frame borders, `═` on the header separator.
- @return {str} Border line.
- @satisfies DES-120 DES-195 DES-196

### fn `def _row(cells: Sequence[str], widths: Sequence[int]) -> list[str]` `priv` (L167-179)
- @brief Build one padded table row.
- @param cells {Sequence[str]} Cell values matching the declared columns.
- @param widths {Sequence[int]} Content width of every column.
- @return {list[str]} Single rendered row line.
- @satisfies DES-120

### fn `def _check_line(text: str, role: str) -> str` `priv` (L182-196)
- @brief Enforce the single-physical-line invariant for one rendered string.
- @details Rejects embedded newlines, carriage returns, tabs, and other control characters so one logical line stays one output line.
- @param text {str} Candidate heading, detail, or cell.
- @param role {str} Human-readable role used in the diagnostic.
- @return {str} The unchanged text when valid.
- @throws {ValueError} When the text contains a control character.
- @satisfies DES-118 DES-119

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`BRANCH`|var|pub|19||
|`LAST`|var|pub|21||
|`INDENT`|var|pub|23||
|`CONTINUE`|var|pub|25||
|`ROOT_DETAIL_INDENT`|var|pub|27||
|`Node`|class|pub|31-45|class Node|
|`render_tree`|fn|pub|48-65|def render_tree(root: Node) -> str|
|`display_width`|fn|pub|68-82|def display_width(text: str) -> int|
|`render_table`|fn|pub|85-116|def render_table(headers: Sequence[str], rows: Iterable[S...|
|`_emit_node`|fn|priv|119-140|def _emit_node(node: Node, ancestors: tuple[bool, ...], i...|
|`_border`|fn|priv|143-164|def _border(widths: Sequence[int], left: str, middle: str...|
|`_row`|fn|priv|167-179|def _row(cells: Sequence[str], widths: Sequence[int]) -> ...|
|`_check_line`|fn|priv|182-196|def _check_line(text: str, role: str) -> str|


---

# schema.py | Python | 533L | 39 symbols | 5 imports | 50 comments
> Path: `src/cli_skills/schema.py`
- @brief Single canonical configuration schema, canonical path grammar, and typed value validation.
- @details The configuration file root object is the `Global` section, so the
file content `{"enabled": [...], "pushover-token": "...",
"pushover-user": "...", "pushover-priority": 0}` is addressed as
`Global` and its keys as `Global:<key>`. Every consumer (path
resolution, typed parsing, validation, defaults, `--print`, `--info`,
help text) derives from the node tree declared here; no parallel
parameter list exists. Value types are `String`, `Integer`, `Float`,
`Boolean`, `Selection`, `Array`, and `Dictionary` (section).
- @satisfies DES-104 DES-107 DES-108 DES-109 DES-110 DES-112 DES-128 DES-134 DES-135 DES-225 DES-226

## Imports
```
from __future__ import annotations
import json
from dataclasses import dataclass
from typing import Any
from .targets import TARGETS
```

## Definitions

- var `ROOT_LABEL = "Application_Configuration"` (L26)
- @brief VIRTUAL display root label of both tree commands.
- @details Never part of a canonical CLI path.
- @satisfies DES-107 DES-118
- var `KIND_SECTION = "section"` (L29)
- @brief Node kind discriminating sections from leaf parameters.
- var `KIND_STRING = "string"` (L30)
- var `KIND_INTEGER = "integer"` (L31)
- var `KIND_FLOAT = "float"` (L32)
- var `KIND_BOOLEAN = "boolean"` (L33)
- var `KIND_SELECTION = "selection"` (L34)
- var `KIND_ARRAY = "array"` (L35)
- var `OP_APPEND = "append"` (L38)
- @brief Canonical array operation tokens reserved for `--set`.
- var `OP_PLUS = "+"` (L39)
- var `OP_INSERT = "insert"` (L40)
- var `STEP_TOKEN = "token"  # nosec B105` (L43)
- @brief Path step kinds produced by `parse_path`.
- var `STEP_INDEX = "index"` (L44)
- var `STEP_APPEND = "append"` (L45)
- var `STEP_INSERT = "insert"` (L46)
### class `class _Absent` `priv` (L49-53)
- @brief Sentinel type marking a schema value without a declared default.
- @details Comparison is identity-based; `NO_DEFAULT` is the single instance.

### class `class SchemaError(ValueError)` : ValueError (L60-66)
- @brief Sentinel marking a schema value without a declared default.
- @brief Signal an invalid configuration path or a schema-invalid value.
- @details Raised by `parse_path`, `coerce_value`, and `validate_value`. Consumers convert it into a stderr diagnostic with exit status 1.
- @satisfies DES-109 DES-112 DES-134

### class `class Node` `@dataclass(frozen=True)` (L70-103)
- @brief One schema node representing a section or a leaf parameter.
- @details `children` holds real configuration nodes only; metadata and tables are generated from these fields and are never nodes.
- @param token {str} Exact canonical schema/CLI token.
- @param kind {str} One of the `KIND_*` constants.
- @param description {str} Concise English description of the option.
- @param type_label {str} Displayed schema type such as `Array[Selection]`.
- @param constraints {str} Displayed constraint summary; empty when unconstrained.
- @param default {Any} JSON-ready default or `NO_DEFAULT`.
- @param children {tuple[Node, ...]} Ordered real child nodes of a section.
- @param item {Node | None} Item schema of an array node.
- @param choices {tuple[str, ...]} Allowed values of a selection node.
- @param meanings {tuple[tuple[str, str], ...]} Ordered `(value, meaning)` pairs.
- @param unique {bool} When `True`, array items MUST NOT repeat.
- @param min_value {int | None} Optional inclusive lower bound for integers.
- @param max_value {int | None} Optional inclusive upper bound for integers.
- @satisfies DES-104 DES-108 DES-125 DES-225 DES-226

- var `CLI_CONSTRAINTS = "one of: " + ", ".join(SUPPORTED_CLIS)` (L125)
- @brief Displayed constraint of the `enabled` array items.
- var `ENABLED_ITEM = Node(` (L128)
- @brief Schema node of one `Global:enabled` array item.
- var `ENABLED = Node(` (L142)
- @brief Schema node of the `Global:enabled` selection array.
- @details Defaults to the empty list, rejects duplicates, and accepts only
canonical CLI names from the adapter registry.
- @satisfies DES-108 DES-112
- var `PUSHOVER_TOKEN = Node(` (L156)
- @brief Schema node of the `Global:pushover-token` application API token.
- @details Stored and displayed in plain text without masking; defaults to empty string.
- @satisfies DES-132 DES-225
- var `PUSHOVER_USER = Node(` (L167)
- @brief Schema node of the `Global:pushover-user` user or group key.
- @details Stored and displayed in plain text without masking; defaults to empty string.
- @satisfies DES-132 DES-225
- var `PUSHOVER_PRIORITY = Node(` (L178)
- @brief Schema node of the `Global:pushover-priority` default message priority.
- @details Integer constrained inclusively to `-2..2`; defaults to `0`.
- @satisfies DES-225 DES-226
- var `GLOBAL = Node(` (L191)
- @brief Schema node of the `Global` section mapped to the configuration file root.
- @satisfies DES-107 DES-126 DES-225
### fn `def has_default(node: Node) -> bool` (L204-212)
- @brief Ordered top-level sections of the canonical schema.
- @brief Report whether a schema value declares a restorable default.
- @details Exactly one section folds onto the configuration file root object.
- @details Sections always declare defaults because every child declares one.
- @param node {Node} Schema node to inspect.
- @return {bool} `True` when `default_value` yields a restorable value.
- @satisfies DES-128

### fn `def default_value(node: Node) -> Any` (L215-228)
- @brief Build a fresh JSON-ready default value for one schema node.
- @details Array defaults are materialized as new lists so callers never mutate schema state. Sections build a mapping of child defaults.
- @param node {Node} Schema node to materialize.
- @return {Any} JSON-ready default value, or `NO_DEFAULT` when undeclared.
- @satisfies DES-108 DES-128

### fn `def default_config() -> dict[str, Any]` (L231-239)
- @brief Build the on-disk default configuration object.
- @details The file root object equals the `Global` section mapping.
- @return {dict[str, Any]} Fresh default configuration.
- @satisfies DES-111

### fn `def example_value(node: Node) -> Any` (L242-272)
- @brief Build a schema-valid example value for one node.
- @details Used by `--print` empty-collection hints and by every `--info` command example, so published examples stay type-valid.
- @param node {Node} Schema node to exemplify.
- @return {Any} Example value accepted by `validate_value` for `node`.
- @throws {SchemaError} When the node kind has no example rule.
- @satisfies DES-121 DES-129

### class `class Step` `@dataclass(frozen=True)` (L276-287)
- @brief One resolved canonical path step.
- @details `kind` is `STEP_TOKEN`, `STEP_INDEX`, `STEP_APPEND`, or `STEP_INSERT`.
- @param kind {str} Step kind.
- @param token {str} Canonical token text of the step.
- @param index {int} Zero-based index for `STEP_INDEX` and `STEP_INSERT`.

### class `class Path` `@dataclass(frozen=True)` (L291-317)
- @brief Fully resolved canonical configuration path.
- @details `steps` omits the top-level section token because the section maps onto the configuration file root object.
- @param text {str} Original path text supplied by the caller.
- @param tokens {tuple[str, ...]} Canonical display tokens including the section.
- @param steps {tuple[Step, ...]} Data-navigation steps for the root object.
- @param node {Node} Schema node addressed by the path.
- @param section {Node} Top-level section owning the path.
- @satisfies DES-107 DES-109
- fn `def display(self) -> str` (L311-317)
  - @brief Return the canonical colon-separated path text.
  - @return {str} Canonical path built from validated tokens.
  - @satisfies DES-107 DES-129

### fn `def parse_index(text: str, path: str) -> int` (L320-333)
- @brief Parse one non-negative decimal array index.
- @details Accepts ASCII digits only; negative signs and non-decimal text raise `SchemaError`.
- @param text {str} Candidate index token.
- @param path {str} Original path text used in the diagnostic.
- @return {int} Parsed zero-based index.
- @throws {SchemaError} When the token is not a non-negative decimal index.
- @satisfies DES-109 DES-134

### fn `def parse_path(text: str) -> Path` (L336-389)
- @brief Resolve one canonical configuration path against the schema.
- @details Walks the node tree token by token. Sections accept declared child tokens only; arrays accept `append`, `+`, `insert:<Idx>`, or `<Idx>`; leaf parameters terminate the path. Indices are validated for syntax here and for bounds during data navigation. Complexity O(T) where T is the token count.
- @param text {str} Canonical colon-separated path; never includes the virtual root.
- @return {Path} Resolved path with canonical tokens and navigation steps.
- @throws {SchemaError} For empty paths, unknown tokens, malformed indices, and paths continuing past a leaf parameter.
- @satisfies DES-104 DES-107 DES-109 DES-110 DES-134

### fn `def validate_value(node: Node, value: Any, path: str) -> Any` (L392-465)
- @brief Validate one JSON value against a schema node.
- @details Sections reject unknown keys and fill declared defaults; arrays validate every item and reject duplicates when `node.unique`; selections accept declared choices only; scalars enforce their JSON type. Complexity O(N) over nested item count.
- @param node {Node} Schema node defining the accepted shape.
- @param value {Any} Decoded JSON value or literal scalar text.
- @param path {str} Canonical path used in diagnostics.
- @return {Any} Validated value with declared defaults filled in.
- @throws {SchemaError} When the value violates the node contract.
- @satisfies DES-108 DES-109 DES-112 DES-226

### fn `def validate_config(config: Any) -> dict[str, Any]` (L468-479)
- @brief Validate a complete configuration object against the schema.
- @details Rejects non-object roots, unknown keys, invalid values, and duplicates; declared defaults fill missing keys.
- @param config {Any} Decoded configuration payload.
- @return {dict[str, Any]} Validated configuration object.
- @throws {SchemaError} When the payload violates the schema.
- @satisfies DES-112 DES-113 DES-114

### fn `def coerce_value(node: Node, text: str, path: str) -> Any` (L482-500)
- @brief Parse one command-line value into the schema type of a node.
- @details String and selection arguments are literal text; every other type requires a strict JSON literal so numbers and booleans stay typed.
- @param node {Node} Target schema node.
- @param text {str} Raw command-line argument.
- @param path {str} Canonical path used in diagnostics.
- @return {Any} Parsed and validated value.
- @throws {SchemaError} When JSON decoding or validation fails.
- @satisfies DES-112 DES-114 DES-115 DES-129

### fn `def _find_section(token: str, text: str) -> Node` `priv` (L503-515)
- @brief Resolve a top-level section token.
- @param token {str} First canonical path token.
- @param text {str} Original path text used in the diagnostic.
- @return {Node} Matching section node.
- @throws {SchemaError} When no section declares the token.

### fn `def _find_child(node: Node, token: str, text: str, display: list[str]) -> Node` `priv` (L518-533)
- @brief Resolve one child token inside a section node.
- @param node {Node} Section node being traversed.
- @param token {str} Candidate child token.
- @param text {str} Original path text used in the diagnostic.
- @param display {list[str]} Resolved display tokens before the token.
- @return {Node} Matching child node.
- @throws {SchemaError} When the section declares no such child.

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`ROOT_LABEL`|var|pub|26||
|`KIND_SECTION`|var|pub|29||
|`KIND_STRING`|var|pub|30||
|`KIND_INTEGER`|var|pub|31||
|`KIND_FLOAT`|var|pub|32||
|`KIND_BOOLEAN`|var|pub|33||
|`KIND_SELECTION`|var|pub|34||
|`KIND_ARRAY`|var|pub|35||
|`OP_APPEND`|var|pub|38||
|`OP_PLUS`|var|pub|39||
|`OP_INSERT`|var|pub|40||
|`STEP_TOKEN`|var|pub|43||
|`STEP_INDEX`|var|pub|44||
|`STEP_APPEND`|var|pub|45||
|`STEP_INSERT`|var|pub|46||
|`_Absent`|class|priv|49-53|class _Absent|
|`SchemaError`|class|pub|60-66|class SchemaError(ValueError)|
|`Node`|class|pub|70-103|class Node|
|`CLI_CONSTRAINTS`|var|pub|125||
|`ENABLED_ITEM`|var|pub|128||
|`ENABLED`|var|pub|142||
|`PUSHOVER_TOKEN`|var|pub|156||
|`PUSHOVER_USER`|var|pub|167||
|`PUSHOVER_PRIORITY`|var|pub|178||
|`GLOBAL`|var|pub|191||
|`has_default`|fn|pub|204-212|def has_default(node: Node) -> bool|
|`default_value`|fn|pub|215-228|def default_value(node: Node) -> Any|
|`default_config`|fn|pub|231-239|def default_config() -> dict[str, Any]|
|`example_value`|fn|pub|242-272|def example_value(node: Node) -> Any|
|`Step`|class|pub|276-287|class Step|
|`Path`|class|pub|291-317|class Path|
|`Path.display`|fn|pub|311-317|def display(self) -> str|
|`parse_index`|fn|pub|320-333|def parse_index(text: str, path: str) -> int|
|`parse_path`|fn|pub|336-389|def parse_path(text: str) -> Path|
|`validate_value`|fn|pub|392-465|def validate_value(node: Node, value: Any, path: str) -> Any|
|`validate_config`|fn|pub|468-479|def validate_config(config: Any) -> dict[str, Any]|
|`coerce_value`|fn|pub|482-500|def coerce_value(node: Node, text: str, path: str) -> Any|
|`_find_section`|fn|priv|503-515|def _find_section(token: str, text: str) -> Node|
|`_find_child`|fn|priv|518-533|def _find_child(node: Node, token: str, text: str, displa...|


---

# settings.py | Python | 178L | 8 symbols | 7 imports | 13 comments
> Path: `src/cli_skills/settings.py`
- @brief Persist user configuration including enabled CLI targets and Pushover settings.
- @details User configuration is a JSON object stored at
`$HOME/.config/cli-skills/config.json` with the canonical `Global`
keys `enabled`, `pushover-token`, `pushover-user`, and
`pushover-priority`.
Loading tolerates missing, unreadable, or malformed content by
returning normalized defaults while preserving all canonical keys.
- @satisfies DES-047 DES-048 DES-131 DES-227

## Imports
```
from __future__ import annotations
import json
import os
import stat
import tempfile
from pathlib import Path
from typing import Any
```

## Definitions

- var `CONFIG_RELATIVE = Path(".config") / "cli-skills" / "config.json"` (L25)
- @brief Configuration path relative to the user home directory.
- @details `$HOME` + `.config/cli-skills/config.json`.
- @satisfies DES-047
### fn `def config_path(home: Path | None = None) -> Path` (L28-37)
- @brief Resolve the user configuration file path.
- @details Joins the effective home directory with `.config/cli-skills/config.json`.
- @param home {Path | None} Optional home-directory override.
- @return {Path} Configuration file path.
- @satisfies DES-047

### fn `def _unique_strings(value: Any) -> list[str]` `priv` (L40-57)
- @brief Filter an arbitrary JSON value into unique non-empty strings.
- @details Preserves first-seen order and drops non-string, empty, and duplicate entries.
- @param value {Any} Candidate JSON value.
- @return {list[str]} Unique strings in first-seen order; empty for non-list input. @complexity O(n) where n is the list length.
- @satisfies DES-048

### fn `def _string_value(value: Any) -> str` `priv` (L66-73)
- @brief Inclusive upper bound for normalized Pushover priorities.
- @brief Normalize an arbitrary JSON value into a string or empty default.
- @param value {Any} Candidate JSON value.
- @return {str} Original string when `value` is a `str`; empty string otherwise.
- @satisfies DES-227

### fn `def _priority_value(value: Any) -> int` `priv` (L76-87)
- @brief Normalize an arbitrary JSON value into a Pushover priority integer.
- @details Accepts strict integers in `-2..2` (excluding `bool`) and falls back to `0` for missing or out-of-range values.
- @param value {Any} Candidate JSON value.
- @return {int} Normalized priority in `-2..2`.
- @satisfies DES-227

### fn `def load_config(home: Path | None = None) -> dict[str, Any]` (L90-120)
- @brief Load the user configuration with normalized defaults for all `Global` keys.
- @details Reads JSON from `config_path`. Missing, unreadable, non-object, or malformed content yields canonical defaults for `enabled`, `pushover-token`, `pushover-user`, and `pushover-priority`. Legacy files containing only `enabled` retain their enabled list and receive normalized Pushover defaults.
- @param home {Path | None} Optional home-directory override.
- @return {dict[str, Any]} Normalized configuration object.
- @note Read and decode errors are handled internally and are not raised.
- @satisfies DES-047 DES-048 DES-131 DES-227

### fn `def save_config(config: dict[str, Any], home: Path | None = None) -> Path` (L123-156)
- @brief Persist normalized configuration to the user configuration file.
- @details Creates parent directories, serializes with two-space indentation and a trailing newline, writes a unique sibling temporary file, flushes and fsyncs it, preserves the existing file mode, and replaces the target atomically. The parent directory is fsynced when the platform allows it. A failed write removes the temporary file so the previous configuration survives unchanged.
- @param config {dict[str, Any]} Configuration object to persist.
- @param home {Path | None} Optional home-directory override.
- @return {Path} Written configuration file path.
- @throws {OSError} When directory creation, writing, syncing, or replacing fails.
- @satisfies DES-047 DES-048 DES-113 DES-114
- @post The configuration file contains the serialized `config` object.

### fn `def _sync_directory(directory: Path) -> None` `priv` (L159-178)
- @brief Flush a directory entry to disk when the platform supports it.
- @details Opens the directory read-only and fsyncs it; unsupported platforms and permission errors are ignored because the file data is already durable and the replacement is already atomic.
- @param directory {Path} Directory containing the replaced configuration file.
- @return {None}
- @satisfies DES-113

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`CONFIG_RELATIVE`|var|pub|25||
|`config_path`|fn|pub|28-37|def config_path(home: Path | None = None) -> Path|
|`_unique_strings`|fn|priv|40-57|def _unique_strings(value: Any) -> list[str]|
|`_string_value`|fn|priv|66-73|def _string_value(value: Any) -> str|
|`_priority_value`|fn|priv|76-87|def _priority_value(value: Any) -> int|
|`load_config`|fn|pub|90-120|def load_config(home: Path | None = None) -> dict[str, Any]|
|`save_config`|fn|pub|123-156|def save_config(config: dict[str, Any], home: Path | None...|
|`_sync_directory`|fn|priv|159-178|def _sync_directory(directory: Path) -> None|


---

# show.py | Python | 307L | 14 symbols | 7 imports | 13 comments
> Path: `src/cli_skills/show.py`
- @brief Render packaged resource inventory, CLI configuration, and installation status.
- @details Builds three deterministic box-drawing-bordered tables: bundled skills from
the manifest, every supported CLI with enabled state and home-relative
skills path, and a per-skill per-enabled-CLI installation status
derived from destination-directory scans.
- @satisfies DES-065 DES-066 REQ-037 REQ-038 REQ-039 REQ-040

## Imports
```
from __future__ import annotations
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any
from .catalog import (
from .settings import load_config
from .targets import TARGETS, resolve_home
```

## Definitions

- var `MAX_CELL_WIDTH = 48` (L28)
- @brief Maximum rendered width of one table cell in characters.
- var `STATUS_OK = "OK"` (L30)
- @brief Status value for a resource whose destination files match the package.
- var `STATUS_MISSING = "MISSING"` (L32)
- @brief Status value for a resource with missing destination directories or files.
- var `STATUS_STALE = "STALE"` (L34)
- @brief Status value for a resource whose destination files differ from the package.
### fn `def _wrap(text: str, width: int) -> list[str]` `priv` (L37-68)
- @brief Wrap one cell value into fixed-width lines on word boundaries.
- @details Collapses whitespace, splits overlong tokens into `width`-sized chunks, and greedily packs words without exceeding `width`.
- @param text {str} Cell value to wrap.
- @param width {int} Maximum line width in characters; MUST be positive.
- @return {list[str]} Rendered lines; `[""]` for an empty value.
- @satisfies DES-066

### fn `def render_table(headers: Sequence[str], rows: Iterable[Sequence[str]], max_width: int = MAX_CELL_WIDTH,) -> str` (L71-127)
- @brief Render a box-drawing-bordered grid table with aligned and wrapped cells.
- @details Column widths are the longest cell capped by `max_width`; the header opens with the rounded `╭─┬╮` border, the header separator is the double line `╞═╪╡`, rows are emitted between `│` verticals, and the table ends with the rounded `╰─┴╯` border. Multi-line cells are padded to the row height.
- @param headers {Sequence[str]} Column header labels.
- @param rows {Iterable[Sequence[str]]} Row cell values; short rows are padded.
- @param max_width {int} Maximum column width in characters.
- @return {str} Rendered table text without trailing newline.
- @satisfies DES-066 DES-195 DES-196

### fn `def border(left: str, middle: str, right: str, fill: str = "─") -> str` (L97-98)
- @brief Render a box-drawing-bordered grid table with aligned and wrapped cells.
- @details Column widths are the longest cell capped by `max_width`; the
header opens with the rounded `╭─┬╮` border, the header separator
is the double line `╞═╪╡`, rows are emitted between `│` verticals,
and the table ends with the rounded `╰─┴╯` border. Multi-line
cells are padded to the row height.
- @param headers {Sequence[str]} Column header labels.
- @param rows {Iterable[Sequence[str]]} Row cell values; short rows are padded.
- @param max_width {int} Maximum column width in characters.
- @return {str} Rendered table text without trailing newline.
- @satisfies DES-066 DES-195 DES-196

### fn `def render(cells: Sequence[str]) -> list[str]` (L104-121)

### fn `def _resource_rows(catalog: dict[str, list[dict[str, str]]],) -> list[tuple[str, str, str, str]]` `priv` (L130-150)
- @brief Build inventory rows from manifest catalog entries.
- @details Emits skills preserving manifest entry order.
- @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
- @return {list[tuple[str, str, str, str]]} `(type, name, file, description)` rows.
- @satisfies REQ-037

### fn `def _cli_rows(config: dict[str, Any], home: Path | None,) -> list[tuple[str, str, str]]` `priv` (L153-177)
- @brief Build CLI configuration rows from the adapter registry.
- @details Reports alphabetical registry order, enabled state, and the home-relative skills destination.
- @param config {dict[str, object]} Normalized user configuration.
- @param home {Path | None} Optional home-directory override.
- @return {list[tuple[str, str, str]]} `(cli, enabled, skills path)` rows.
- @satisfies REQ-038 DES-092

### fn `def _files_match(source: Path, destination: Path, accepted: tuple[bytes, ...] = ()) -> str` `priv` (L180-201)
- @brief Compare one packaged file with its installed destination file.
- @details A destination file whose bytes equal the packaged bytes or any explicitly accepted variant byte string matches.
- @param source {Path} Packaged file path.
- @param destination {Path} Installed destination file path.
- @param accepted {tuple[bytes, ...]} Additional destination byte strings accepted as equal to the packaged file.
- @return {str} `OK` for identical or accepted bytes, `MISSING` for absent destination, `STALE` for differing bytes or unreadable content.
- @satisfies REQ-040 REQ-082

### fn `def _skill_status(source: Path, destination: Path) -> str` `priv` (L204-231)
- @brief Compare a packaged skill directory with its installed copy.
- @details Every packaged regular file except the never-installed `DEBUG.md` must exist in the destination with identical bytes. The `SKILL.md` comparison additionally accepts the canonical debug-appended variant, so an installation performed with `--enable-skills-debug` reports `OK`.
- @param source {Path} Packaged skill directory.
- @param destination {Path} Installed skill destination directory.
- @return {str} `OK` when all files match; `MISSING` when the package or a destination file is absent; `STALE` on content mismatch.
- @satisfies REQ-040 REQ-082 DES-217

### fn `def _install_rows(catalog: dict[str, list[dict[str, str]]], config: dict[str, Any], home: Path | None,) -> list[tuple[str, str, str, str, str]]` `priv` (L234-271)
- @brief Build per-skill per-enabled-CLI installation status rows.
- @details Scans adapter destination directories for each manifest skill and emits rows only for CLIs present in the enabled configuration.
- @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
- @param config {dict[str, object]} Normalized user configuration.
- @param home {Path | None} Optional home-directory override.
- @return {list[tuple[str, str, str, str, str]]} `(type, name, cli, enabled, installed)` rows.
- @satisfies REQ-039 REQ-040

### fn `def build_show(home: Path | None = None) -> str` (L274-307)
- @brief Build the complete `show` report text.
- @details Renders the packaged-resource inventory, CLI configuration, and installation status tables in this order.
- @param home {Path | None} Optional home-directory override for deterministic destination resolution.
- @return {str} Report text with three titled tables separated by blank lines.
- @throws {OSError} When the manifest or bundled resources cannot be read.
- @satisfies DES-065 REQ-037 REQ-038 REQ-039 REQ-042

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`MAX_CELL_WIDTH`|var|pub|28||
|`STATUS_OK`|var|pub|30||
|`STATUS_MISSING`|var|pub|32||
|`STATUS_STALE`|var|pub|34||
|`_wrap`|fn|priv|37-68|def _wrap(text: str, width: int) -> list[str]|
|`render_table`|fn|pub|71-127|def render_table(headers: Sequence[str], rows: Iterable[S...|
|`border`|fn|pub|97-98|def border(left: str, middle: str, right: str, fill: str ...|
|`render`|fn|pub|104-121|def render(cells: Sequence[str]) -> list[str]|
|`_resource_rows`|fn|priv|130-150|def _resource_rows(catalog: dict[str, list[dict[str, str]...|
|`_cli_rows`|fn|priv|153-177|def _cli_rows(config: dict[str, Any], home: Path | None,)...|
|`_files_match`|fn|priv|180-201|def _files_match(source: Path, destination: Path, accepte...|
|`_skill_status`|fn|priv|204-231|def _skill_status(source: Path, destination: Path) -> str|
|`_install_rows`|fn|priv|234-271|def _install_rows(catalog: dict[str, list[dict[str, str]]...|
|`build_show`|fn|pub|274-307|def build_show(home: Path | None = None) -> str|


---

# targets.py | Python | 317L | 21 symbols | 6 imports | 27 comments
> Path: `src/cli_skills/targets.py`
- @brief Provide per-CLI skill installation adapters.
- @details Defines the `CliTarget` abstraction and one concrete adapter for each
supported CLI: `antigravity`, `claude`, `codex`, `copilot`, `opencode`,
`openclaw`, and `pi`.
Adapters resolve user-level skill destination directories from a home
root and provide deterministic copy algorithms for skills.
Shared copy primitives synchronize packaged trees, overwrite changed
files, and prune destination entries absent from the package.
Removal primitives delete managed skill directories while preserving
unmanaged destination entries.
- @satisfies PRJ-010 PRJ-011 DES-049 DES-050 DES-051 DES-052 DES-053 DES-054 DES-090 DES-091 DES-092 DES-055 DES-056 DES-057 DES-058 DES-063 REQ-048 REQ-051 REQ-052

## Imports
```
from __future__ import annotations
import shutil
from abc import ABC, abstractmethod
from collections.abc import Iterable
from pathlib import Path
from .catalog import DEBUG_FILE, SKILL_FILE, debug_overlay_bytes
```

## Definitions

### fn `def resolve_home(home: Path | None) -> Path` (L26-36)
- @brief Resolve the user home directory used for destination paths.
- @details Returns the explicit override when provided; otherwise resolves `Path.home()`. Centralizes home resolution for deterministic tests and adapter reuse.
- @param home {Path | None} Optional home-directory override.
- @return {Path} Effective home directory path.
- @satisfies DES-049

### fn `def sync_skill_tree(source: Path, destination: Path, debug_overlay: bool = False) -> None` (L39-88)
- @brief Replace a destination skill directory with packaged contents.
- @details Copies the source tree recursively with overwrite, excluding the packaged `DEBUG.md` from every installation mode. With `debug_overlay` set and the packaged skill carrying a `DEBUG.md`, the destination `SKILL.md` receives the canonical debug-appended bytes; otherwise the plain packaged `SKILL.md` is installed. Destination files and directories absent from the effective package, including any stale destination `DEBUG.md`, are removed. Pruning runs deepest-first to keep directory removal safe.
- @param source {Path} Packaged skill directory containing `SKILL.md`.
- @param destination {Path} Target skill directory named after `source.name`.
- @param debug_overlay {bool} When `True`, install the packaged `DEBUG.md` appended to the destination `SKILL.md`.
- @return {None}
- @throws {OSError} When directory creation, copying, or pruning fails.
- @satisfies DES-055 DES-056 DES-057 DES-063 REQ-080 REQ-081
- @pre `source` MUST be an existing directory.
- @post `destination` contains exactly the effective source tree paths and contents; no destination `DEBUG.md` file exists. @complexity O(S + D) where S is source entries and D is destination entries.

### class `class CliTarget(ABC)` : ABC (L91-155)
- @brief Abstract adapter for a supported CLI installation target.
- @details Subclasses declare the CLI name and resolve the user-level skill destination directory. Base methods implement deterministic skill-tree synchronization and managed skill removal.
- @satisfies DES-049 REQ-048
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L104-110)
  - @brief Resolve the CLI user-level skills destination directory.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} Skills destination directory.
  - @satisfies DES-050 DES-051 DES-052 DES-053 DES-054
- fn `def install_skills(self, sources: Iterable[Path], home: Path | None = None, debug_overlay: bool = False) -> int` (L112-131)
  - @brief Resolve the CLI user-level skills destination directory.
  - @brief Install packaged skill directories into this CLI destination.
  - @details Synchronizes each source directory into `<skills_dir>/<source.name>` using `sync_skill_tree`, forwarding the debug-overlay installation mode.
  - @param home {Path | None} Optional home-directory override.
  - @param sources {Iterable[Path]} Packaged skill directories.
  - @param home {Path | None} Optional home-directory override.
  - @param debug_overlay {bool} When `True`, append each packaged `DEBUG.md` to the installed `SKILL.md`.
  - @return {Path} Skills destination directory.
  - @return {int} Number of processed skill directories.
  - @throws {OSError} When synchronization fails.
  - @satisfies DES-050 DES-051 DES-052 DES-053 DES-054
  - @satisfies DES-055 DES-056 DES-057 DES-063 REQ-080 REQ-081
- fn `def remove_skills(self, names: Iterable[str], home: Path | None = None) -> int` (L133-155)
  - @brief Remove managed skill directories from this CLI destination.
  - @details Deletes `<skills_dir>/<name>` recursively for each name. Missing destinations count as removed and do not raise. Destination entries outside `names` are preserved and no directory is created. Complexity O(N) deletions where N is the number of names.
  - @param names {Iterable[str]} Managed skill directory names.
  - @param home {Path | None} Optional home-directory override.
  - @return {int} Number of processed names; missing destinations count as removed.
  - @throws {OSError} When recursive directory deletion fails.
  - @satisfies REQ-048 REQ-051 REQ-052

### class `class PiTarget(CliTarget)` : CliTarget (L157-173)
- @brief Installation adapter for the `pi` coding agent.
- @details Installs skills under `$HOME/.pi/agent/skills`.
- @satisfies DES-050
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L166-173)
  - @brief Installation adapter for the `pi` coding agent.
  - @brief Resolve the pi user-level skills directory.
  - @details Installs skills under `$HOME/.pi/agent/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.pi/agent/skills`.
  - @satisfies DES-050
  - @satisfies DES-050

### class `class OpenClawTarget(CliTarget)` : CliTarget (L176-192)
- @brief Installation adapter for the `openclaw` agent workspace.
- @details Installs skills under `$HOME/.openclaw/workspace/skills`.
- @satisfies DES-051
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L185-192)
  - @brief Installation adapter for the `openclaw` agent workspace.
  - @brief Resolve the openclaw user-level skills directory.
  - @details Installs skills under `$HOME/.openclaw/workspace/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.openclaw/workspace/skills`.
  - @satisfies DES-051
  - @satisfies DES-051

### class `class CodexTarget(CliTarget)` : CliTarget (L195-211)
- @brief Installation adapter for the `codex` CLI.
- @details Installs skills under `$HOME/.codex/skills`.
- @satisfies DES-052
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L204-211)
  - @brief Installation adapter for the `codex` CLI.
  - @brief Resolve the codex user-level skills directory.
  - @details Installs skills under `$HOME/.codex/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.codex/skills`.
  - @satisfies DES-052
  - @satisfies DES-052

### class `class CopilotTarget(CliTarget)` : CliTarget (L214-230)
- @brief Installation adapter for the `copilot` CLI.
- @details Installs skills under `$HOME/.copilot/skills`.
- @satisfies DES-091
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L223-230)
  - @brief Installation adapter for the `copilot` CLI.
  - @brief Resolve the copilot user-level skills directory.
  - @details Installs skills under `$HOME/.copilot/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.copilot/skills`.
  - @satisfies DES-091
  - @satisfies DES-091

### class `class AntigravityTarget(CliTarget)` : CliTarget (L233-249)
- @brief Installation adapter for Google Antigravity.
- @details Installs skills under `$HOME/.gemini/config/skills`.
- @satisfies DES-053
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L242-249)
  - @brief Installation adapter for Google Antigravity.
  - @brief Resolve the antigravity user-level skills directory.
  - @details Installs skills under `$HOME/.gemini/config/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.gemini/config/skills`.
  - @satisfies DES-053
  - @satisfies DES-053

### class `class OpenCodeTarget(CliTarget)` : CliTarget (L252-268)
- @brief Installation adapter for the `opencode` CLI.
- @details Installs skills under `$HOME/.config/opencode/skills`.
- @satisfies DES-090
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L261-268)
  - @brief Installation adapter for the `opencode` CLI.
  - @brief Resolve the opencode user-level skills directory.
  - @details Installs skills under `$HOME/.config/opencode/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.config/opencode/skills`.
  - @satisfies DES-090
  - @satisfies DES-090

### class `class ClaudeTarget(CliTarget)` : CliTarget (L271-287)
- @brief Installation adapter for the `claude` CLI.
- @details Installs skills under `$HOME/.claude/skills`.
- @satisfies DES-054
- fn `def skills_dir(self, home: Path | None = None) -> Path` (L280-287)
  - @brief Installation adapter for the `claude` CLI.
  - @brief Resolve the claude user-level skills directory.
  - @details Installs skills under `$HOME/.claude/skills`.
  - @param home {Path | None} Optional home-directory override.
  - @return {Path} `$HOME/.claude/skills`.
  - @satisfies DES-054
  - @satisfies DES-054

### fn `def resolve_target(name: str) -> CliTarget | None` (L308-317)
- @brief Registry of supported CLI adapters keyed by canonical CLI name.
- @brief Resolve a CLI adapter by canonical name.
- @details Alphabetical key order defines the supported-name listing in
diagnostics and `show` tables.
- @details Trims surrounding whitespace and lowercases the input before a registry lookup.
- @param name {str} CLI name supplied on the command line.
- @return {CliTarget | None} Matching adapter; `None` when unsupported.
- @satisfies DES-049 DES-092
- @satisfies REQ-026

## Symbol Index
|Symbol|Kind|Vis|Lines|Sig|
|---|---|---|---|---|
|`resolve_home`|fn|pub|26-36|def resolve_home(home: Path | None) -> Path|
|`sync_skill_tree`|fn|pub|39-88|def sync_skill_tree(source: Path, destination: Path, debu...|
|`CliTarget`|class|pub|91-155|class CliTarget(ABC)|
|`CliTarget.skills_dir`|fn|pub|104-110|def skills_dir(self, home: Path | None = None) -> Path|
|`CliTarget.install_skills`|fn|pub|112-131|def install_skills(self, sources: Iterable[Path], home: P...|
|`CliTarget.remove_skills`|fn|pub|133-155|def remove_skills(self, names: Iterable[str], home: Path ...|
|`PiTarget`|class|pub|157-173|class PiTarget(CliTarget)|
|`PiTarget.skills_dir`|fn|pub|166-173|def skills_dir(self, home: Path | None = None) -> Path|
|`OpenClawTarget`|class|pub|176-192|class OpenClawTarget(CliTarget)|
|`OpenClawTarget.skills_dir`|fn|pub|185-192|def skills_dir(self, home: Path | None = None) -> Path|
|`CodexTarget`|class|pub|195-211|class CodexTarget(CliTarget)|
|`CodexTarget.skills_dir`|fn|pub|204-211|def skills_dir(self, home: Path | None = None) -> Path|
|`CopilotTarget`|class|pub|214-230|class CopilotTarget(CliTarget)|
|`CopilotTarget.skills_dir`|fn|pub|223-230|def skills_dir(self, home: Path | None = None) -> Path|
|`AntigravityTarget`|class|pub|233-249|class AntigravityTarget(CliTarget)|
|`AntigravityTarget.skills_dir`|fn|pub|242-249|def skills_dir(self, home: Path | None = None) -> Path|
|`OpenCodeTarget`|class|pub|252-268|class OpenCodeTarget(CliTarget)|
|`OpenCodeTarget.skills_dir`|fn|pub|261-268|def skills_dir(self, home: Path | None = None) -> Path|
|`ClaudeTarget`|class|pub|271-287|class ClaudeTarget(CliTarget)|
|`ClaudeTarget.skills_dir`|fn|pub|280-287|def skills_dir(self, home: Path | None = None) -> Path|
|`resolve_target`|fn|pub|308-317|def resolve_target(name: str) -> CliTarget | None|


---

# __init__.py | Python | 9L | 0 symbols | 0 imports | 1 comments
> Path: `src/resources/__init__.py`
- @brief Mark `src/resources` as the bundled skills package `cli_skills.resources`.
- @details Provides an importable package for the `src/resources` data tree. Setuptools
maps this directory to `cli_skills/resources` in the `cli-skills` distribution
so downstream LLM agents resolve bundled artifacts via `importlib.resources`
under `cli_skills.resources`.
- @satisfies PRJ-006 PRJ-007 DES-020


---

## Traceability Index (SRS -> Symbols)

| Requirement ID | Symbols |
|---|---|
| **CTN-006** | `src/cli_skills/core.py:_http_json (L149)`, `src/cli_skills/core.py:check_version (L284)` |
| **CTN-007** | `src/cli_skills/core.py:check_version (L284)` |
| **CTN-008** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-009** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-010** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-011** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-012** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-013** | `src/cli_skills/core.py:check_version (L284)` |
| **DES-018** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-019** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-020** | `src/cli_skills/catalog.py:RESOURCES_ROOT (L25)`, `src/resources/__init__.py (file)` |
| **DES-021** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:build_catalog (L325)`, `src/cli_skills/catalog.py:write_catalog (L357)` |
| **DES-022** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-023** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-024** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-047** | `src/cli_skills/settings.py (file)`, `src/cli_skills/settings.py:CONFIG_RELATIVE (L25)`, `src/cli_skills/settings.py:config_path (L28)`, `src/cli_skills/settings.py:load_config (L90)`, `src/cli_skills/settings.py:save_config (L123)` |
| **DES-048** | `src/cli_skills/settings.py (file)`, `src/cli_skills/settings.py:_unique_strings (L40)`, `src/cli_skills/settings.py:load_config (L90)`, `src/cli_skills/settings.py:save_config (L123)` |
| **DES-049** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:resolve_home (L26)`, `src/cli_skills/targets.py:CliTarget (L91)`, `src/cli_skills/targets.py:resolve_target (L308)` |
| **DES-050** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:skills_dir (L104)`, `src/cli_skills/targets.py:install_skills (L112)`, `src/cli_skills/targets.py:PiTarget (L157)`, `src/cli_skills/targets.py:skills_dir (L166)` |
| **DES-051** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:skills_dir (L104)`, `src/cli_skills/targets.py:install_skills (L112)`, `src/cli_skills/targets.py:OpenClawTarget (L176)`, `src/cli_skills/targets.py:skills_dir (L185)` |
| **DES-052** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:skills_dir (L104)`, `src/cli_skills/targets.py:install_skills (L112)`, `src/cli_skills/targets.py:CodexTarget (L195)`, `src/cli_skills/targets.py:skills_dir (L204)` |
| **DES-053** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:skills_dir (L104)`, `src/cli_skills/targets.py:install_skills (L112)`, `src/cli_skills/targets.py:AntigravityTarget (L233)`, `src/cli_skills/targets.py:skills_dir (L242)` |
| **DES-054** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:skills_dir (L104)`, `src/cli_skills/targets.py:install_skills (L112)`, `src/cli_skills/targets.py:ClaudeTarget (L271)`, `src/cli_skills/targets.py:skills_dir (L280)` |
| **DES-055** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:_skill_directories (L69)`, `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **DES-056** | `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **DES-057** | `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **DES-058** | `src/cli_skills/targets.py (file)` |
| **DES-062** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:_skill_directories (L69)`, `src/cli_skills/installer.py:install_target (L99)` |
| **DES-063** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **DES-064** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **DES-065** | `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:build_show (L274)` |
| **DES-066** | `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:_wrap (L37)`, `src/cli_skills/show.py:render_table (L71)`, `src/cli_skills/show.py:border (L97)` |
| **DES-067** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:SKILL_FILE (L29)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-068** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-069** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-070** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-071** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-072** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-073** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:SkillLayoutError (L56)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:build_catalog (L325)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **DES-082** | `src/cli_skills/core.py:GITHUB_GIT_URL (L49)`, `src/cli_skills/core.py:_develop_argv (L52)`, `src/cli_skills/core.py:_latest_release_ref (L248)`, `src/cli_skills/core.py:_upgrade_command (L531)` |
| **DES-089** | `src/cli_skills/core.py:main (L652)` |
| **DES-090** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:OpenCodeTarget (L252)`, `src/cli_skills/targets.py:skills_dir (L261)` |
| **DES-091** | `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:CopilotTarget (L214)`, `src/cli_skills/targets.py:skills_dir (L223)` |
| **DES-092** | `src/cli_skills/core.py:_unsupported (L403)`, `src/cli_skills/show.py:_cli_rows (L153)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:resolve_target (L308)` |
| **DES-103** | `src/cli_skills/core.py:UPGRADE_FORCE (L44)`, `src/cli_skills/core.py:_develop_argv (L52)`, `src/cli_skills/core.py:UPGRADE_DEVELOP_FORCE (L79)`, `src/cli_skills/core.py:_upgrade_command (L531)`, `src/cli_skills/core.py:main (L652)` |
| **DES-104** | `src/cli_skills/configops.py (file)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:Node (L70)`, `src/cli_skills/schema.py:parse_path (L336)` |
| **DES-105** | `src/cli_skills/core.py:CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py:_configure (L559)`, `src/cli_skills/core.py:main (L652)` |
| **DES-106** | `src/cli_skills/core.py:CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py:_configure (L559)`, `src/cli_skills/core.py:main (L652)` |
| **DES-107** | `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:ROOT_LABEL (L26)`, `src/cli_skills/schema.py:GLOBAL (L191)`, `src/cli_skills/schema.py:Path (L291)`, `src/cli_skills/schema.py:display (L311)`, `src/cli_skills/schema.py:parse_path (L336)` |
| **DES-108** | `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:Node (L70)`, `src/cli_skills/schema.py:ENABLED (L142)`, `src/cli_skills/schema.py:default_value (L215)`, `src/cli_skills/schema.py:validate_value (L392)` |
| **DES-109** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:ConfigError (L24)`, `src/cli_skills/configops.py:ensure_initialized (L33)`, `src/cli_skills/configops.py:get_value (L100)`, `src/cli_skills/configops.py:_parse (L241)`, `src/cli_skills/configops.py:_navigate (L257)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:SchemaError (L60)`, `src/cli_skills/schema.py:Path (L291)`, `src/cli_skills/schema.py:parse_index (L320)`, `src/cli_skills/schema.py:parse_path (L336)`, `src/cli_skills/schema.py:validate_value (L392)` |
| **DES-110** | `src/cli_skills/configops.py:get_value (L100)`, `src/cli_skills/configops.py:apply_set (L114)`, `src/cli_skills/configops.py:_navigate (L257)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:parse_path (L336)` |
| **DES-111** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:ensure_initialized (L33)`, `src/cli_skills/configops.py:read_config (L52)`, `src/cli_skills/configops.py:read_raw (L66)`, `src/cli_skills/configops.py:set_path (L192)`, `src/cli_skills/configops.py:unset_path (L217)`, `src/cli_skills/core.py:_configure (L559)`, `src/cli_skills/schema.py:default_config (L231)` |
| **DES-112** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:read_strict (L79)`, `src/cli_skills/configops.py:apply_set (L114)`, `src/cli_skills/configops.py:set_path (L192)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:SchemaError (L60)`, `src/cli_skills/schema.py:ENABLED (L142)`, `src/cli_skills/schema.py:validate_value (L392)`, `src/cli_skills/schema.py:validate_config (L468)`, `src/cli_skills/schema.py:coerce_value (L482)` |
| **DES-113** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:set_path (L192)`, `src/cli_skills/configops.py:unset_path (L217)`, `src/cli_skills/schema.py:validate_config (L468)`, `src/cli_skills/settings.py:save_config (L123)`, `src/cli_skills/settings.py:_sync_directory (L159)` |
| **DES-114** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:ConfigError (L24)`, `src/cli_skills/configops.py:ensure_initialized (L33)`, `src/cli_skills/configops.py:read_strict (L79)`, `src/cli_skills/configops.py:apply_unset (L157)`, `src/cli_skills/configops.py:set_path (L192)`, `src/cli_skills/configops.py:unset_path (L217)`, `src/cli_skills/schema.py:validate_config (L468)`, `src/cli_skills/schema.py:coerce_value (L482)`, `src/cli_skills/settings.py:save_config (L123)` |
| **DES-115** | `src/cli_skills/configops.py:read_config (L52)`, `src/cli_skills/configops.py:get_value (L100)`, `src/cli_skills/core.py:_configure (L559)`, `src/cli_skills/schema.py:coerce_value (L482)` |
| **DES-116** | `src/cli_skills/configops.py:read_raw (L66)`, `src/cli_skills/core.py:_configure (L559)` |
| **DES-117** | `src/cli_skills/configops.py:ConfigError (L24)`, `src/cli_skills/configops.py:ensure_initialized (L33)`, `src/cli_skills/configops.py:_parse (L241)`, `src/cli_skills/core.py:_configure (L559)` |
| **DES-118** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:render_print (L33)`, `src/cli_skills/configview.py:build_print (L48)`, `src/cli_skills/configview.py:render_info (L69)`, `src/cli_skills/configview.py:build_info (L82)`, `src/cli_skills/render.py (file)`, `src/cli_skills/render.py:Node (L31)`, `src/cli_skills/render.py:render_tree (L48)`, `src/cli_skills/render.py:_emit_node (L119)`, `src/cli_skills/render.py:_check_line (L182)`, `src/cli_skills/schema.py:ROOT_LABEL (L26)` |
| **DES-119** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:_print_section (L101)`, `src/cli_skills/render.py (file)`, `src/cli_skills/render.py:Node (L31)`, `src/cli_skills/render.py:render_tree (L48)`, `src/cli_skills/render.py:_emit_node (L119)`, `src/cli_skills/render.py:_check_line (L182)` |
| **DES-120** | `src/cli_skills/render.py (file)`, `src/cli_skills/render.py:display_width (L68)`, `src/cli_skills/render.py:render_table (L85)`, `src/cli_skills/render.py:_border (L143)`, `src/cli_skills/render.py:_row (L167)` |
| **DES-121** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:_print_leaf (L139)`, `src/cli_skills/configview.py:_print_array (L166)`, `src/cli_skills/render.py:render_table (L85)`, `src/cli_skills/schema.py:example_value (L242)` |
| **DES-122** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:render_print (L33)`, `src/cli_skills/configview.py:build_print (L48)`, `src/cli_skills/configview.py:_print_child (L125)`, `src/cli_skills/configview.py:_print_leaf (L139)`, `src/cli_skills/configview.py:_json (L323)` |
| **DES-123** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:render_print (L33)`, `src/cli_skills/configview.py:_print_child (L125)`, `src/cli_skills/configview.py:_print_leaf (L139)`, `src/cli_skills/configview.py:_print_array (L166)`, `src/cli_skills/configview.py:_require_item (L335)`, `src/cli_skills/render.py:render_table (L85)` |
| **DES-124** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:_print_child (L125)`, `src/cli_skills/configview.py:_print_leaf (L139)`, `src/cli_skills/configview.py:_selection_rows (L262)` |
| **DES-125** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:render_info (L69)`, `src/cli_skills/configview.py:build_info (L82)`, `src/cli_skills/configview.py:_info_section (L190)`, `src/cli_skills/configview.py:_info_child (L206)`, `src/cli_skills/configview.py:_info_leaf (L219)`, `src/cli_skills/configview.py:_allowed_rows (L278)`, `src/cli_skills/configview.py:_type_text (L295)`, `src/cli_skills/schema.py:Node (L70)` |
| **DES-126** | `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:render_info (L69)`, `src/cli_skills/configview.py:build_info (L82)`, `src/cli_skills/configview.py:_print_section (L101)`, `src/cli_skills/configview.py:_info_section (L190)`, `src/cli_skills/schema.py:GLOBAL (L191)` |
| **DES-127** | `src/cli_skills/configview.py:render_print (L33)`, `src/cli_skills/configview.py:build_print (L48)`, `src/cli_skills/configview.py:render_info (L69)`, `src/cli_skills/configview.py:build_info (L82)`, `src/cli_skills/configview.py:_print_section (L101)`, `src/cli_skills/render.py (file)`, `src/cli_skills/render.py:render_tree (L48)` |
| **DES-128** | `src/cli_skills/configops.py:apply_unset (L157)`, `src/cli_skills/configops.py:unset_path (L217)`, `src/cli_skills/configview.py:_info_leaf (L219)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:has_default (L204)`, `src/cli_skills/schema.py:default_value (L215)` |
| **DES-129** | `src/cli_skills/configops.py:apply_set (L114)`, `src/cli_skills/configview.py (file)`, `src/cli_skills/configview.py:_info_leaf (L219)`, `src/cli_skills/configview.py:_argument (L307)`, `src/cli_skills/schema.py:example_value (L242)`, `src/cli_skills/schema.py:display (L311)`, `src/cli_skills/schema.py:coerce_value (L482)` |
| **DES-130** | `src/cli_skills/core.py:CONFIG_COMMANDS (L131)`, `src/cli_skills/core.py:_configure (L559)`, `src/cli_skills/core.py:main (L652)` |
| **DES-131** | `src/cli_skills/core.py:_enable (L415)`, `src/cli_skills/core.py:_disable (L441)`, `src/cli_skills/settings.py (file)`, `src/cli_skills/settings.py:load_config (L90)` |
| **DES-132** | `src/cli_skills/configops.py:read_config (L52)`, `src/cli_skills/configview.py:_json (L323)`, `src/cli_skills/schema.py:PUSHOVER_TOKEN (L156)`, `src/cli_skills/schema.py:PUSHOVER_USER (L167)` |
| **DES-133** | `src/cli_skills/configview.py (file)` |
| **DES-134** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:get_value (L100)`, `src/cli_skills/configops.py:apply_set (L114)`, `src/cli_skills/configops.py:apply_unset (L157)`, `src/cli_skills/configops.py:_navigate (L257)`, `src/cli_skills/configops.py:_check_index (L286)`, `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:SchemaError (L60)`, `src/cli_skills/schema.py:parse_index (L320)`, `src/cli_skills/schema.py:parse_path (L336)` |
| **DES-135** | `src/cli_skills/configops.py (file)`, `src/cli_skills/configops.py:apply_set (L114)`, `src/cli_skills/configops.py:apply_unset (L157)`, `src/cli_skills/schema.py (file)` |
| **DES-157** | `src/cli_skills/catalog.py:RESOURCES_ROOT (L25)` |
| **DES-195** | `src/cli_skills/render.py:render_table (L85)`, `src/cli_skills/render.py:_border (L143)`, `src/cli_skills/show.py:render_table (L71)`, `src/cli_skills/show.py:border (L97)` |
| **DES-196** | `src/cli_skills/render.py:render_table (L85)`, `src/cli_skills/render.py:_border (L143)`, `src/cli_skills/show.py:render_table (L71)`, `src/cli_skills/show.py:border (L97)` |
| **DES-200** | `src/cli_skills/core.py:INSTALL_STATUS_HEADERS (L30)`, `src/cli_skills/core.py:_install (L468)` |
| **DES-203** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:DEBUG_FILE (L32)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)` |
| **DES-204** | `src/cli_skills/catalog.py (file)` |
| **DES-217** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:debug_overlay_bytes (L106)`, `src/cli_skills/show.py:_skill_status (L204)` |
| **DES-218** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-219** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SEMVER_PATTERN (L53)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-220** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:_decode_block_scalar (L152)`, `src/cli_skills/catalog.py:_fold_block (L191)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-221** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:BLOCK_SCALAR_INDICATORS (L50)`, `src/cli_skills/catalog.py:_unquote_yaml_scalar (L129)`, `src/cli_skills/catalog.py:_decode_block_scalar (L152)`, `src/cli_skills/catalog.py:_fold_block (L191)`, `src/cli_skills/catalog.py:_parse_frontmatter (L229)`, `src/cli_skills/catalog.py:build_catalog (L325)` |
| **DES-222** | `src/cli_skills/catalog.py (file)`, `src/cli_skills/catalog.py:REQUIRED_FRONTMATTER_KEYS (L41)`, `src/cli_skills/catalog.py:SEMVER_PATTERN (L53)`, `src/cli_skills/catalog.py:SkillFrontmatterError (L66)`, `src/cli_skills/catalog.py:validate_skill_layout (L77)`, `src/cli_skills/catalog.py:validate_skill_frontmatter (L280)`, `src/cli_skills/catalog.py:build_catalog (L325)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_status_rows (L131)`, `src/cli_skills/installer.py:uninstall_enabled (L209)` |
| **DES-225** | `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:Node (L70)`, `src/cli_skills/schema.py:PUSHOVER_TOKEN (L156)`, `src/cli_skills/schema.py:PUSHOVER_USER (L167)`, `src/cli_skills/schema.py:PUSHOVER_PRIORITY (L178)`, `src/cli_skills/schema.py:GLOBAL (L191)` |
| **DES-226** | `src/cli_skills/schema.py (file)`, `src/cli_skills/schema.py:Node (L70)`, `src/cli_skills/schema.py:PUSHOVER_PRIORITY (L178)`, `src/cli_skills/schema.py:validate_value (L392)` |
| **DES-227** | `src/cli_skills/settings.py (file)`, `src/cli_skills/settings.py:_string_value (L66)`, `src/cli_skills/settings.py:_priority_value (L76)`, `src/cli_skills/settings.py:load_config (L90)` |
| **DES-228** | `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:send_notification (L270)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **DES-229** | `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:PUSHOVER_ENDPOINT (L27)`, `src/cli_skills/pushover.py:PUSHOVER_TIMEOUT (L31)`, `src/cli_skills/pushover.py:build_payload (L203)`, `src/cli_skills/pushover.py:send_notification (L270)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **PRJ-006** | `src/resources/__init__.py (file)` |
| **PRJ-007** | `src/resources/__init__.py (file)` |
| **PRJ-009** | `src/cli_skills/installer.py (file)` |
| **PRJ-010** | `src/cli_skills/targets.py (file)` |
| **PRJ-011** | `src/cli_skills/installer.py (file)`, `src/cli_skills/targets.py (file)` |
| **REQ-001** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-002** | `src/cli_skills/core.py:PYPI_ENDPOINT (L24)`, `src/cli_skills/core.py:_http_json (L149)`, `src/cli_skills/core.py:fetch_pypi_latest (L167)`, `src/cli_skills/core.py:check_version (L284)` |
| **REQ-003** | `src/cli_skills/core.py:fetch_pypi_latest (L167)`, `src/cli_skills/core.py:check_version (L284)` |
| **REQ-004** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-005** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-006** | `src/cli_skills/core.py:_report_line (L269)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-007** | `src/cli_skills/core.py:main (L652)` |
| **REQ-008** | `src/cli_skills/core.py:main (L652)` |
| **REQ-009** | `src/cli_skills/core.py:main (L652)` |
| **REQ-010** | `src/cli_skills/core.py:UPGRADE (L39)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:_upgrade_command (L531)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-011** | `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-012** | `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-013** | `src/cli_skills/core.py:main (L652)` |
| **REQ-014** | `src/cli_skills/core.py:main (L652)` |
| **REQ-015** | `src/cli_skills/core.py:main (L652)` |
| **REQ-016** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-017** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-018** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-019** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-020** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-021** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-022** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-023** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-024** | `src/cli_skills/core.py:_enable (L415)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-025** | `src/cli_skills/core.py:_disable (L441)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-026** | `src/cli_skills/core.py:_unsupported (L403)`, `src/cli_skills/core.py:_enable (L415)`, `src/cli_skills/core.py:_disable (L441)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/targets.py:resolve_target (L308)` |
| **REQ-027** | `src/cli_skills/core.py:_enable (L415)`, `src/cli_skills/core.py:_disable (L441)` |
| **REQ-028** | `src/cli_skills/core.py:_enable (L415)`, `src/cli_skills/core.py:_disable (L441)` |
| **REQ-029** | `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:InstallSummary (L38)`, `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **REQ-030** | `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **REQ-031** | `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **REQ-032** | `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **REQ-034** | `src/cli_skills/core.py:main (L652)` |
| **REQ-035** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:InstallError (L28)`, `src/cli_skills/installer.py:_skill_directories (L69)` |
| **REQ-037** | `src/cli_skills/core.py:_show (L518)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:_resource_rows (L130)`, `src/cli_skills/show.py:build_show (L274)` |
| **REQ-038** | `src/cli_skills/core.py:_show (L518)`, `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:_cli_rows (L153)`, `src/cli_skills/show.py:build_show (L274)` |
| **REQ-039** | `src/cli_skills/core.py:_show (L518)`, `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:_install_rows (L234)`, `src/cli_skills/show.py:build_show (L274)` |
| **REQ-040** | `src/cli_skills/show.py (file)`, `src/cli_skills/show.py:_files_match (L180)`, `src/cli_skills/show.py:_skill_status (L204)`, `src/cli_skills/show.py:_install_rows (L234)` |
| **REQ-042** | `src/cli_skills/core.py:_show (L518)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/show.py:build_show (L274)` |
| **REQ-043** | `src/cli_skills/core.py:_post_upgrade_install (L357)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-044** | `src/cli_skills/core.py:_post_upgrade_install (L357)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-045** | `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-046** | `src/cli_skills/core.py:_post_upgrade_install (L357)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-047** | `src/cli_skills/core.py:_uninstall (L496)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_target (L180)`, `src/cli_skills/installer.py:uninstall_enabled (L209)` |
| **REQ-048** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_target (L180)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:CliTarget (L91)`, `src/cli_skills/targets.py:remove_skills (L133)` |
| **REQ-051** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_target (L180)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:remove_skills (L133)` |
| **REQ-052** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_target (L180)`, `src/cli_skills/targets.py (file)`, `src/cli_skills/targets.py:remove_skills (L133)` |
| **REQ-053** | `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_enabled (L209)` |
| **REQ-054** | `src/cli_skills/core.py:_uninstall (L496)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py:UninstallSummary (L55)` |
| **REQ-055** | `src/cli_skills/core.py:_uninstall (L496)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-056** | `src/cli_skills/core.py:_uninstall (L496)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:uninstall_enabled (L209)` |
| **REQ-057** | `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py:install_status_rows (L131)` |
| **REQ-058** | `src/cli_skills/core.py:_post_upgrade_install (L357)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-059** | `src/cli_skills/core.py:fetch_pypi_latest (L167)`, `src/cli_skills/core.py:check_version (L284)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-060** | `src/cli_skills/core.py:_report_line (L269)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-061** | `src/cli_skills/core.py:_http_json (L149)`, `src/cli_skills/core.py:_github_tag (L185)`, `src/cli_skills/core.py:fetch_github_latest (L203)`, `src/cli_skills/core.py:_report_line (L269)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-062** | `src/cli_skills/core.py:_github_tag (L185)`, `src/cli_skills/core.py:fetch_github_latest (L203)`, `src/cli_skills/core.py:_latest_release_ref (L248)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-063** | `src/cli_skills/core.py:GITHUB_GIT_URL (L49)`, `src/cli_skills/core.py:_develop_argv (L52)`, `src/cli_skills/core.py:UPGRADE_DEVELOP (L74)`, `src/cli_skills/core.py:fetch_github_latest (L203)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:_upgrade_command (L531)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-064** | `src/cli_skills/core.py:main (L652)` |
| **REQ-065** | `src/cli_skills/core.py:main (L652)` |
| **REQ-066** | `src/cli_skills/core.py:_failure_reason (L224)`, `src/cli_skills/core.py:_latest_release_ref (L248)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-067** | `src/cli_skills/core.py:UPGRADE_FORCE (L44)`, `src/cli_skills/core.py:_develop_argv (L52)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:_upgrade_command (L531)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-068** | `src/cli_skills/core.py:_develop_argv (L52)`, `src/cli_skills/core.py:UPGRADE_DEVELOP_FORCE (L79)`, `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:_upgrade_command (L531)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-069** | `src/cli_skills/core.py:_run_upgrade (L382)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-070** | `src/cli_skills/core.py:HELP (L96)`, `src/cli_skills/core.py:_report_line (L269)`, `src/cli_skills/core.py:main (L652)` |
| **REQ-071** | `src/cli_skills/core.py:main (L652)` |
| **REQ-077** | `src/cli_skills/core.py:check_version (L284)` |
| **REQ-078** | `src/cli_skills/core.py:main (L652)` |
| **REQ-079** | `src/cli_skills/core.py:main (L652)` |
| **REQ-080** | `src/cli_skills/catalog.py:DEBUG_FILE (L32)`, `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/installer.py:install_status_rows (L131)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **REQ-081** | `src/cli_skills/catalog.py:DEBUG_FILE (L32)`, `src/cli_skills/catalog.py:debug_overlay_bytes (L106)`, `src/cli_skills/core.py:_install (L468)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/installer.py (file)`, `src/cli_skills/installer.py:install_target (L99)`, `src/cli_skills/installer.py:install_status_rows (L131)`, `src/cli_skills/targets.py:sync_skill_tree (L39)`, `src/cli_skills/targets.py:install_skills (L112)` |
| **REQ-082** | `src/cli_skills/catalog.py:debug_overlay_bytes (L106)`, `src/cli_skills/show.py:_files_match (L180)`, `src/cli_skills/show.py:_skill_status (L204)` |
| **REQ-083** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:parse_args (L123)`, `src/cli_skills/pushover.py:build_payload (L203)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **REQ-084** | `src/cli_skills/core.py:main (L652)` |
| **REQ-085** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:TITLE_MAX_LENGTH (L35)`, `src/cli_skills/pushover.py:MESSAGE_MAX_LENGTH (L39)`, `src/cli_skills/pushover.py:PRIORITY_MIN (L43)`, `src/cli_skills/pushover.py:PRIORITY_MAX (L47)`, `src/cli_skills/pushover.py:USAGE (L63)`, `src/cli_skills/pushover.py:PushoverUsageError (L69)`, `src/cli_skills/pushover.py:PushoverError (L78)`, `src/cli_skills/pushover.py:parse_priority (L100)`, `src/cli_skills/pushover.py:parse_args (L123)` |
| **REQ-086** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:PushoverError (L78)`, `src/cli_skills/pushover.py:load_credentials (L154)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **REQ-087** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:EMERGENCY_PRIORITY (L51)`, `src/cli_skills/pushover.py:EMERGENCY_RETRY (L55)`, `src/cli_skills/pushover.py:EMERGENCY_EXPIRE (L59)`, `src/cli_skills/pushover.py:PushoverResult (L88)`, `src/cli_skills/pushover.py:build_payload (L203)`, `src/cli_skills/pushover.py:send_notification (L270)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **REQ-088** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:PushoverResult (L88)`, `src/cli_skills/pushover.py:send_notification (L270)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
| **REQ-089** | `src/cli_skills/core.py:_pushover (L622)`, `src/cli_skills/core.py:main (L652)`, `src/cli_skills/pushover.py (file)`, `src/cli_skills/pushover.py:PushoverError (L78)`, `src/cli_skills/pushover.py:_redact (L236)`, `src/cli_skills/pushover.py:_extract_api_errors (L251)`, `src/cli_skills/pushover.py:send_notification (L270)`, `src/cli_skills/pushover.py:send_from_config (L350)` |
