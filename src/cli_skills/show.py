"""
@file show.py
@brief Render packaged resource inventory, CLI configuration, and installation status.
@details Builds three deterministic box-drawing-bordered tables: bundled skills from
         the manifest, every supported CLI with enabled state and home-relative
         skills path, and a per-skill per-enabled-CLI installation status
         derived from destination-directory scans.
@satisfies DES-065 DES-066 REQ-037 REQ-038 REQ-039 REQ-040
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

from .catalog import (
    DEBUG_FILE,
    RESOURCES_ROOT,
    SKILL_FILE,
    build_catalog,
    debug_overlay_bytes,
)
from .settings import load_config
from .targets import TARGETS, resolve_home

## @brief Maximum rendered width of one table cell in characters.
MAX_CELL_WIDTH = 48
## @brief Status value for a resource whose destination files match the package.
STATUS_OK = "OK"
## @brief Status value for a resource with missing destination directories or files.
STATUS_MISSING = "MISSING"
## @brief Status value for a resource whose destination files differ from the package.
STATUS_STALE = "STALE"


def _wrap(text: str, width: int) -> list[str]:
    """
    @brief Wrap one cell value into fixed-width lines on word boundaries.
    @details Collapses whitespace, splits overlong tokens into `width`-sized
             chunks, and greedily packs words without exceeding `width`.
    @param text {str} Cell value to wrap.
    @param width {int} Maximum line width in characters; MUST be positive.
    @return {list[str]} Rendered lines; `[""]` for an empty value.
    @satisfies DES-066
    """
    normalized = " ".join(str(text).split())
    if not normalized:
        return [""]
    lines: list[str] = []
    current = ""
    for word in normalized.split(" "):
        while len(word) > width:
            if current:
                lines.append(current)
                current = ""
            lines.append(word[:width])
            word = word[width:]
        if not current:
            current = word
        elif len(current) + 1 + len(word) <= width:
            current = f"{current} {word}"
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines or [""]


def render_table(
    headers: Sequence[str],
    rows: Iterable[Sequence[str]],
    max_width: int = MAX_CELL_WIDTH,
) -> str:
    """
    @brief Render a box-drawing-bordered grid table with aligned and wrapped cells.
    @details Column widths are the longest cell capped by `max_width`; the
             header opens with the rounded `╭─┬╮` border, the header separator
             is the double line `╞═╪╡`, rows are emitted between `│` verticals,
             and the table ends with the rounded `╰─┴╯` border. Multi-line
             cells are padded to the row height.
    @param headers {Sequence[str]} Column header labels.
    @param rows {Iterable[Sequence[str]]} Row cell values; short rows are padded.
    @param max_width {int} Maximum column width in characters.
    @return {str} Rendered table text without trailing newline.
    @satisfies DES-066 DES-195 DES-196
    """
    data = [[str(cell) for cell in row] for row in rows]
    columns = len(headers)
    widths = []
    for index in range(columns):
        lengths = [len(str(headers[index]))]
        lengths.extend(len(row[index]) for row in data if index < len(row))
        widths.append(max(1, min(max(lengths), max(1, max_width))))

    def border(left: str, middle: str, right: str, fill: str = "─") -> str:
        return left + middle.join(fill * (width + 2) for width in widths) + right

    top = border("╭", "┬", "╮")
    separator = border("╞", "╪", "╡", "═")
    bottom = border("╰", "┴", "╯")

    def render(cells: Sequence[str]) -> list[str]:
        wrapped = [
            _wrap(cells[index] if index < len(cells) else "", widths[index])
            for index in range(columns)
        ]
        height = max(len(part) for part in wrapped)
        lines: list[str] = []
        for line_index in range(height):
            parts = [
                wrapped[index][line_index] if line_index < len(wrapped[index]) else ""
                for index in range(columns)
            ]
            lines.append(
                "│ "
                + " │ ".join(part.ljust(widths[index]) for index, part in enumerate(parts))
                + " │"
            )
        return lines

    lines = [top, *render(list(headers)), separator]
    for row in data:
        lines.extend(render(row))
    lines.append(bottom)
    return "\n".join(lines)


def _resource_rows(
    catalog: dict[str, list[dict[str, str]]],
) -> list[tuple[str, str, str, str]]:
    """
    @brief Build inventory rows from manifest catalog entries.
    @details Emits skills preserving manifest entry order.
    @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
    @return {list[tuple[str, str, str, str]]} `(type, name, file, description)` rows.
    @satisfies REQ-037
    """
    rows: list[tuple[str, str, str, str]] = []
    for entry in catalog.get("skills", []):
        rows.append(
            (
                "Skill",
                entry.get("name", ""),
                entry.get("file", ""),
                entry.get("description", ""),
            )
        )
    return rows


def _cli_rows(
    config: dict[str, Any],
    home: Path | None,
) -> list[tuple[str, str, str]]:
    """
    @brief Build CLI configuration rows from the adapter registry.
    @details Reports alphabetical registry order, enabled state, and the
             home-relative skills destination.
    @param config {dict[str, object]} Normalized user configuration.
    @param home {Path | None} Optional home-directory override.
    @return {list[tuple[str, str, str]]} `(cli, enabled, skills path)` rows.
    @satisfies REQ-038 DES-092
    """
    enabled = set(config.get("enabled", []))
    root = resolve_home(home)
    rows: list[tuple[str, str, str]] = []
    for name, target in TARGETS.items():
        rows.append(
            (
                name,
                "yes" if name in enabled else "no",
                target.skills_dir(home).relative_to(root).as_posix(),
            )
        )
    return rows


def _files_match(source: Path, destination: Path, accepted: tuple[bytes, ...] = ()) -> str:
    """
    @brief Compare one packaged file with its installed destination file.
    @details A destination file whose bytes equal the packaged bytes or any
            explicitly accepted variant byte string matches.
    @param source {Path} Packaged file path.
    @param destination {Path} Installed destination file path.
    @param accepted {tuple[bytes, ...]} Additional destination byte strings
            accepted as equal to the packaged file.
    @return {str} `OK` for identical or accepted bytes, `MISSING` for absent
            destination, `STALE` for differing bytes or unreadable content.
    @satisfies REQ-040 REQ-082
    """
    try:
        if not destination.is_file():
            return STATUS_MISSING
        data = destination.read_bytes()
        if data != source.read_bytes() and data not in accepted:
            return STATUS_STALE
    except OSError:
        return STATUS_STALE
    return STATUS_OK


def _skill_status(source: Path, destination: Path) -> str:
    """
    @brief Compare a packaged skill directory with its installed copy.
    @details Every packaged regular file except the never-installed
             `DEBUG.md` must exist in the destination with identical bytes.
             The `SKILL.md` comparison additionally accepts the canonical
             debug-appended variant, so an installation performed with
             `--enable-skills-debug` reports `OK`.
    @param source {Path} Packaged skill directory.
    @param destination {Path} Installed skill destination directory.
    @return {str} `OK` when all files match; `MISSING` when the package or a
            destination file is absent; `STALE` on content mismatch.
    @satisfies REQ-040 REQ-082 DES-217
    """
    if not source.is_dir() or not destination.is_dir():
        return STATUS_MISSING
    found = False
    for path in sorted(source.rglob("*")):
        if not path.is_file() or path.name == DEBUG_FILE:
            continue
        found = True
        accepted: tuple[bytes, ...] = ()
        if path.name == SKILL_FILE and (source / DEBUG_FILE).is_file():
            accepted = (debug_overlay_bytes(source),)
        status = _files_match(path, destination / path.relative_to(source), accepted)
        if status != STATUS_OK:
            return status
    return STATUS_OK if found else STATUS_MISSING


def _install_rows(
    catalog: dict[str, list[dict[str, str]]],
    config: dict[str, Any],
    home: Path | None,
) -> list[tuple[str, str, str, str, str]]:
    """
    @brief Build per-skill per-enabled-CLI installation status rows.
    @details Scans adapter destination directories for each manifest skill
             and emits rows only for CLIs present in the enabled
             configuration.
    @param catalog {dict[str, list[dict[str, str]]]} Manifest catalog.
    @param config {dict[str, object]} Normalized user configuration.
    @param home {Path | None} Optional home-directory override.
    @return {list[tuple[str, str, str, str, str]]} `(type, name, cli, enabled,
            installed)` rows.
    @satisfies REQ-039 REQ-040
    """
    enabled = set(config.get("enabled", []))
    targets = [(name, target) for name, target in TARGETS.items() if name in enabled]
    rows: list[tuple[str, str, str, str, str]] = []
    for entry in catalog.get("skills", []):
        relative = entry.get("file", "")
        source = RESOURCES_ROOT / relative
        for name, target in targets:
            status = _skill_status(
                source.parent,
                target.skills_dir(home) / source.parent.name,
            )
            rows.append(
                (
                    "Skill",
                    entry.get("name", ""),
                    name,
                    "yes",
                    status,
                )
            )
    return rows


def build_show(home: Path | None = None) -> str:
    """
    @brief Build the complete `show` report text.
    @details Renders the packaged-resource inventory, CLI configuration, and
             installation status tables in this order.
    @param home {Path | None} Optional home-directory override for deterministic
            destination resolution.
    @return {str} Report text with three titled tables separated by blank lines.
    @throws {OSError} When the manifest or bundled resources cannot be read.
    @satisfies DES-065 REQ-037 REQ-038 REQ-039 REQ-042
    """
    catalog = build_catalog()
    config = load_config(home)
    return "\n".join(
        [
            "Packaged Resources",
            render_table(
                ("Type", "Name", "File", "Description"),
                _resource_rows(catalog),
            ),
            "",
            "CLI Configuration",
            render_table(
                ("CLI", "Enabled", "Skills Path"),
                _cli_rows(config, home),
            ),
            "",
            "Installation Status",
            render_table(
                ("Type", "Name", "CLI", "Enabled", "Installed"),
                _install_rows(catalog, config, home),
            ),
        ]
    )
