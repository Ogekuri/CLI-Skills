"""
@file catalog.py
@brief Generate the skills manifest for `src/resources`.
@details Deterministic generator for `src/resources/manifest.json`. Recursively
         scans `src/resources/skills` for `SKILL.md` files, validates each
         skill directory against the canonical support layout, parses YAML
         frontmatter including double-quoted scalars and folded multi-line
         blocks, validates all required frontmatter tags (`name`,
         `description`, `argument-hint`, `version`, `usage`), and emits entries
         sorted by relative path. Single maintenance path guaranteeing each
         manifest description equals its source frontmatter `description`
         string (exact match).
@satisfies DES-018 DES-019 DES-021 DES-022 DES-023 DES-024 DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-203 DES-204 DES-217 DES-218 DES-219 DES-220 DES-221 DES-222
"""

from __future__ import annotations

import importlib.resources as ires
import json
import re
from pathlib import Path

## @brief Bundled resources root resolved through the `cli_skills.resources` package.
## @details Setuptools maps `src/resources` to the `cli_skills/resources` distribution path, so the wheel installs no top-level `resources` package. @satisfies DES-020 DES-157
RESOURCES_ROOT = Path(str(ires.files("cli_skills.resources")))
MANIFEST_PATH = RESOURCES_ROOT / "manifest.json"
## @brief Canonical name of the skill definition file at the skill root.
## @satisfies DES-067
SKILL_FILE = "SKILL.md"
## @brief Canonical name of the debug overlay file at the skill root.
## @details Packaged next to `SKILL.md`; appended to the installed `SKILL.md` only when installation runs with `--enable-skills-debug`, and never installed as a separate destination file. @satisfies DES-203 REQ-080 REQ-081
DEBUG_FILE = "DEBUG.md"
## @brief Canonical skill support subdirectory names allowed at the skill root.
## @details Any other root directory or non-`SKILL.md` root file violates DES-067.
SKILL_SUPPORT_DIRECTORIES = ("scripts", "references", "assets", "images")
## @brief Canonical nested subdirectory names allowed directly under `references`.
## @details Any other nested directory under `references` violates DES-069 and DES-070.
REFERENCE_SUPPORT_DIRECTORIES = ("images",)
## @brief Mandatory YAML frontmatter tag names required in every bundled `SKILL.md`.
## @details Enforced during catalog generation by `validate_skill_frontmatter`. @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
REQUIRED_FRONTMATTER_KEYS = (
    "name",
    "description",
    "argument-hint",
    "version",
    "usage",
)
## @brief Supported YAML block-scalar header indicators handled by `_parse_frontmatter`.
## @details Covers folded (`>`, `>-`, `>+`) and literal (`|`, `|-`, `|+`) multi-line scalar blocks. @satisfies DES-221
BLOCK_SCALAR_INDICATORS = frozenset({">", ">-", ">+", "|", "|-", "|+"})
## @brief Semantic version pattern `x.y.z` required for the frontmatter `version` tag.
## @details Matches three dot-separated decimal integers without prefixes or suffixes. @satisfies DES-219 DES-222
SEMVER_PATTERN = re.compile(r"^\d+\.\d+\.\d+$")


class SkillLayoutError(ValueError):
    """
    @brief Signal a bundled skill layout that violates the canonical support layout.
    @details Raised by `validate_skill_layout` when a skill root contains an
             entry outside the canonical support subdirectories or when
             `references` contains a non-canonical subdirectory.
    @satisfies DES-073
    """


class SkillFrontmatterError(ValueError):
    """
    @brief Signal a bundled skill `SKILL.md` frontmatter contract violation.
    @details Raised by `validate_skill_frontmatter` when a skill omits any
             mandatory frontmatter tag (`name`, `description`, `argument-hint`,
             `version`, `usage`), leaves a mandatory tag blank, or declares a
             `version` outside the `x.y.z` semantic version syntax.
    @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
    """


def validate_skill_layout(skill_dir: Path) -> None:
    """
    @brief Validate a bundled skill directory against the canonical support layout.
    @details Accepts `SKILL.md` and `DEBUG.md` plus the canonical support
             subdirectories at the skill root; accepts only `images` as a
             nested directory directly under `references`. Non-canonical root
             files and directories are rejected. Complexity O(E) where E is
             the number of root entries plus direct `references` entries.
    @param skill_dir {Path} Packaged skill directory containing `SKILL.md`.
    @return {None}
    @throws {SkillLayoutError} When a root entry or a nested `references`
            directory violates DES-067 through DES-072.
    @satisfies DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-203
    @pre `skill_dir` MUST be an existing directory.
    @post The directory layout is canonical or an exception is raised.
    """
    for entry in sorted(skill_dir.iterdir()):
        if entry.name in (SKILL_FILE, DEBUG_FILE) and entry.is_file():
            continue
        if entry.is_dir() and entry.name in SKILL_SUPPORT_DIRECTORIES:
            continue
        raise SkillLayoutError(f"Invalid skill entry: {entry}")
    references = skill_dir / "references"
    if references.is_dir():
        for entry in sorted(references.iterdir()):
            if entry.is_dir() and entry.name not in REFERENCE_SUPPORT_DIRECTORIES:
                raise SkillLayoutError(f"Invalid references entry: {entry}")


def debug_overlay_bytes(skill_dir: Path) -> bytes:
    """
    @brief Build the canonical debug-appended `SKILL.md` bytes for one skill.
    @details Single combine algorithm shared by installation and
             installation-status comparison: the packaged `SKILL.md` bytes,
             normalized to end with exactly one newline, followed by one
             blank line and the packaged `DEBUG.md` bytes verbatim. The
             overlay is additive and never alters the operative skill text.
    @param skill_dir {Path} Packaged skill directory holding `SKILL.md` and
            `DEBUG.md`.
    @return {bytes} Debug-appended `SKILL.md` content.
    @throws {OSError} When `SKILL.md` or `DEBUG.md` cannot be read.
    @satisfies DES-217 REQ-081 REQ-082
    @pre `skill_dir` MUST contain the `SKILL.md` and `DEBUG.md` root files.
    @post The returned bytes are deterministic for identical packaged files.
    """
    skill = (skill_dir / SKILL_FILE).read_bytes()
    overlay = (skill_dir / DEBUG_FILE).read_bytes()
    if not skill.endswith(b"\n"):
        skill += b"\n"
    return skill + b"\n" + overlay


def _unquote_yaml_scalar(raw: str) -> str:
    """
    @brief Decode a single-line YAML scalar value into plain text.
    @details Decodes double-quoted scalars with JSON escape semantics (falling
             back to quote stripping on non-JSON escape sequences), decodes
             single-quoted scalars by unescaping doubled single quotes, and
             returns unquoted scalars unchanged. Complexity O(N) for scalar
             length N.
    @param raw {str} Trimmed raw scalar token from a frontmatter line.
    @return {str} Unquoted scalar text.
    @satisfies DES-221
    """
    if len(raw) >= 2 and raw[0] == '"' and raw[-1] == '"':
        try:
            decoded = json.loads(raw)
        except json.JSONDecodeError:
            return raw[1:-1]
        return decoded if isinstance(decoded, str) else raw[1:-1]
    if len(raw) >= 2 and raw[0] == "'" and raw[-1] == "'":
        return raw[1:-1].replace("''", "'")
    return raw


def _decode_block_scalar(block_lines: list[str], indicator: str) -> str:
    """
    @brief Decode indented YAML block-scalar lines into normalized text.
    @details Computes the minimum leading-space indentation across non-blank
             lines and strips that common prefix. Applies YAML block-scalar
             chomping: the clip default keeps one trailing newline, `-` strips
             every trailing newline, and `+` keeps every trailing blank line as
             a newline. Lines are joined with newlines for literal (`|`)
             indicators. For folded (`>`) indicators consecutive content lines
             at the block indentation are joined with single spaces, a run of N
             blank lines between content lines becomes N newlines, and lines
             indented deeper than the block indentation keep their own line
             breaks verbatim. Complexity O(N) over total block characters.
    @param block_lines {list[str]} Raw indented and blank lines belonging to
           the block scalar.
    @param indicator {str} YAML block-scalar header indicator (`>`, `>-`, `>+`,
           `|`, `|-`, `|+`).
    @return {str} Decoded multi-line or folded scalar string with the chomped
            trailing newline; empty string when no non-blank line is present.
    @satisfies DES-220 DES-221
    """
    if not any(line.strip() for line in block_lines):
        return ""
    indent = min(
        len(line) - len(line.lstrip(" ")) for line in block_lines if line.strip()
    )
    content = [line[indent:] if len(line) >= indent else "" for line in block_lines]
    while content and not content[-1].strip():
        content.pop()
    if indicator.startswith("|"):
        body = "\n".join(content)
    else:
        body = _fold_block(content)
    if indicator.endswith("-"):
        return body
    kept = "\n" * (len(block_lines) - len(content)) if indicator.endswith("+") else ""
    return body + "\n" + kept


def _fold_block(content: list[str]) -> str:
    """
    @brief Fold dedented block-scalar content lines per YAML folded style.
    @details Emits content lines in order. A run of N blank lines before a
             content line contributes N newline characters instead of a space;
             when that run follows content and the next content line is indented
             deeper than the block indentation, or follows such a line, one
             additional newline preserves its own line break; the first content
             line is emitted verbatim; any other adjacent content line is joined
             with one space. Complexity O(N) over the total characters of
             `content`.
    @param content {list[str]} Dedented, non-trailing-blank-free block lines;
           may contain interior blank lines.
    @return {str} Folded block text without the chomped trailing newline.
    @satisfies DES-220 DES-221
    """
    parts: list[str] = []
    blank_run = 0
    previous_indented = False
    for line in content:
        if not line.strip():
            blank_run += 1
            continue
        indented = line[:1].isspace()
        if not parts:
            separator = "\n" * blank_run
        elif blank_run:
            separator = "\n" * (blank_run + (1 if indented or previous_indented else 0))
        elif indented or previous_indented:
            separator = "\n"
        else:
            separator = " "
        parts.append(separator + line)
        blank_run = 0
        previous_indented = indented
    return "".join(parts)


def _parse_frontmatter(text: str) -> dict[str, str]:
    """
    @brief Parse top-level key/value fields from a YAML frontmatter block.
    @details Scans lines between the opening and closing `---` delimiters.
             Ignores blank lines, comment lines, and stray indented lines so
             indented block content is never misinterpreted as frontmatter keys.
             Decodes single-line quoted or plain scalars via
             `_unquote_yaml_scalar` and multi-line folded or literal blocks via
             `_decode_block_scalar`. Complexity O(L) for L frontmatter lines.
    @param text {str} Raw file text (UTF-8).
    @return {dict[str, str]} Top-level frontmatter key-to-string mapping; empty
            when opening or closing `---` delimiters are absent.
    @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-221
    @pre `text` MUST be a string.
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = 1
    while end < len(lines) and lines[end].strip() != "---":
        end += 1
    if end >= len(lines):
        return {}
    fields: dict[str, str] = {}
    index = 1
    while index < end:
        line = lines[index]
        if not line.strip() or line.lstrip().startswith("#") or line[0].isspace():
            index += 1
            continue
        if ":" not in line:
            index += 1
            continue
        key, _, raw_value = line.partition(":")
        key = key.strip()
        value = raw_value.strip()
        index += 1
        if value in BLOCK_SCALAR_INDICATORS:
            block_lines: list[str] = []
            while index < end:
                candidate = lines[index]
                if candidate.strip() and not candidate[0].isspace():
                    break
                block_lines.append(candidate)
                index += 1
            fields[key] = _decode_block_scalar(block_lines, value)
        else:
            fields[key] = _unquote_yaml_scalar(value)
    return fields


def validate_skill_frontmatter(skill_path: Path, meta: dict[str, str]) -> None:
    """
    @brief Validate parsed frontmatter metadata for one bundled `SKILL.md`.
    @details Verifies that every tag in `REQUIRED_FRONTMATTER_KEYS` is present
             and non-empty after whitespace stripping, and that `version`
             matches the semantic version pattern `x.y.z`. Complexity O(K) for
             K required keys.
    @param skill_path {Path} Path of the `SKILL.md` file being validated.
    @param meta {dict[str, str]} Parsed frontmatter key/value mapping from
           `_parse_frontmatter`.
    @return {None}
    @throws {SkillFrontmatterError} When any mandatory tag is missing or empty,
            or when `version` does not match `x.y.z`.
    @satisfies DES-018 DES-019 DES-218 DES-219 DES-220 DES-222
    @pre `meta` MUST be the mapping returned by `_parse_frontmatter`.
    @post All required frontmatter tags are present and syntactically valid, or
          `SkillFrontmatterError` is raised.
    """
    missing = [
        key for key in REQUIRED_FRONTMATTER_KEYS if not meta.get(key, "").strip()
    ]
    if missing:
        raise SkillFrontmatterError(
            f"Invalid skill frontmatter in {skill_path}: missing required tags: {', '.join(missing)}"
        )
    version = meta["version"]
    if not SEMVER_PATTERN.fullmatch(version):
        raise SkillFrontmatterError(
            f"Invalid skill frontmatter version in {skill_path}: {version!r}"
        )


def _discover_skills(root: Path) -> list[Path]:
    """
    @brief Discover `SKILL.md` files under `root/skills`.
    @details Recursively collects every file named `SKILL.md`, sorted by path.
    @param root {Path} Resources root directory.
    @return {List[Path]} Sorted `SKILL.md` file paths.
    """
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        return []
    return sorted(p for p in skills_dir.rglob("SKILL.md") if p.is_file())


def build_catalog(
    resources_root: Path = RESOURCES_ROOT,
) -> dict[str, list[dict[str, str]]]:
    """
    @brief Build the skills catalog dictionary.
    @details Validates each skill directory layout and YAML frontmatter
             contract, extracts frontmatter metadata, and emits entries sorted
             by relative path. Complexity O(S * L) for S skills of L lines.
    @param resources_root {Path} Resources root directory to scan.
    @return {Dict[str, List[Dict[str, str]]]} Catalog with a `skills` list;
            each entry contains `file`, `name`, `description`.
    @throws {SkillLayoutError} When a discovered skill directory violates the
            canonical support layout.
    @throws {SkillFrontmatterError} When a discovered `SKILL.md` omits any
            mandatory frontmatter tag or declares a non-semver `version`.
    @satisfies DES-018 DES-019 DES-021 DES-022 DES-023 DES-024 DES-067 DES-068 DES-069 DES-070 DES-071 DES-072 DES-073 DES-218 DES-219 DES-220 DES-221 DES-222
    """
    catalog: dict[str, list[dict[str, str]]] = {"skills": []}
    for path in _discover_skills(resources_root):
        validate_skill_layout(path.parent)
        meta = _parse_frontmatter(path.read_text(encoding="utf-8"))
        validate_skill_frontmatter(path, meta)
        catalog["skills"].append(
            {
                "file": path.relative_to(resources_root).as_posix(),
                "name": meta["name"],
                "description": meta["description"],
            }
        )
    return catalog


def write_catalog(
    resources_root: Path = RESOURCES_ROOT,
    dest: Path = MANIFEST_PATH,
) -> Path:
    """
    @brief Write the catalog to the JSON manifest file.
    @details Serializes `build_catalog` output deterministically with UTF-8
             encoding, two-space indent, no ASCII escaping, and trailing newline.
    @param resources_root {Path} Resources root directory to scan.
    @param dest {Path} Destination JSON manifest file path.
    @return {Path} The written manifest file path.
    @satisfies DES-021
    """
    catalog = build_catalog(resources_root)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return dest
