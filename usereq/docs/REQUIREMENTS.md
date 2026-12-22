# cli-skills Requirements

## 1. Introduction

### 1.1 Document Rules

- **DOC-001**: MUST write and maintain this document in English.
- **DOC-002**: MUST use RFC 2119 keywords for normative requirements.
- **DOC-003**: MUST assign each requirement a unique, stable ID using the DOC, PRJ, CTN, DES, or REQ prefix.
- **DOC-004**: MUST NOT renumber, reuse, or repurpose requirement IDs outside a dedicated reorganization workflow that provides an old-to-new mapping.
- **DOC-005**: MUST express each requirement as one testable sentence in the canonical requirement-line format.
- **DOC-006**: MUST keep the first line as a level-1 title without YAML front matter or in-document revision history.

### 1.2 Project Scope

Python CLI application `cli-skills` provides management commands, online release checks, and bundled LLM agent skills, and is published on PyPI and installable with Astral uv and uvx. This specification derives exclusively from the user request.

The application installs bundled skills into user-level configuration directories of supported LLM agent CLIs when those CLIs are enabled.

The `uninstall` command removes the skills previously installed by `install` from the destinations of every enabled CLI.

The distribution package provides the additional `skills` console-script executable bound to the same application entry point as `cli-skills`.

Assumptions:

- A valid latest-release response with no newer version is a negative outcome that uses the one-day delay without any notification.
- On a failed check, the cache preserves the last successful timestamp when available; its idle-time is calculated from the failed attempt so the one-day delay is effective. Before any success, the successful timestamps are null.
- Cache field names, human-readable timestamp format, version comparison rules, command-specific help content, and exit codes are unspecified and may be selected during implementation.
- Supported CLI names are `antigravity`, `claude`, `codex`, `copilot`, `mistral-vibe`, `openclaw`, `opencode`, and `pi`; prompt installation is out of scope.
- The user configuration file `$HOME/.config/cli-skills/config.json` stores enabled CLIs and Pushover settings.
- Every bundled skill packages a `DEBUG.md` overlay file at its skill root; skills without debug instructions ship an empty `DEBUG.md` placeholder.
- The `eatspot-discovery` skill content is specified exclusively by its packaged `SKILL.md` operative instructions and its `DEBUG.md` debug overlay.

## 2. Project Requirements

### 2.1 Project Functions

- **PRJ-001**: MUST provide a Python command-line application named `cli-skills`.
- **PRJ-002**: MUST provide management commands independently of application core logic.
- **PRJ-003**: MUST support local execution through `scripts/cli-skills.sh`.
- **PRJ-004**: MUST support installation using Astral uv and on-the-fly execution using uvx.
- **PRJ-005**: MUST check online for newer releases using a local idle-time cache.
- **PRJ-006**: MUST distribute LLM agent skills together with the `cli-skills` program under `src/resources`.
- **PRJ-007**: MUST maintain skills under `src/resources/skills`.
- **PRJ-009**: MUST install bundled skills into user-level configuration directories of supported LLM agent CLIs.
- **PRJ-010**: MUST support installation targets `antigravity`, `claude`, `codex`, `copilot`, `opencode`, `openclaw`, and `pi`.
- **PRJ-011**: MUST remove installed bundled skills from enabled CLI destinations through the `uninstall` command.
- **PRJ-012**: MUST publish the `cli-skills` package to PyPI through OIDC Trusted Publishing from the `release-pypi.yml` workflow.
- **PRJ-013**: MUST run every release-workflow step for a tagged version on any branch and publish to PyPI only when the tag is on `master`.
- **PRJ-014**: MUST provide `scripts/pre-release-check.sh` performing toolchain, lockfile, static source, syntax, unit-test, build, and release-artifact validation checks before an official release, then cleaning generated outputs.
- **PRJ-017**: MUST distribute the `skills` executable alongside the `cli-skills` executable in the same `cli-skills` distribution package.
- **PRJ-018**: MUST provide `scripts/build.sh` generating the complete release distribution set into `dist/`, runnable independently of `scripts/pre-release-check.sh`.
- **PRJ-021**: MUST empty the release output directory, preserving the directory itself, at the start of `scripts/build.sh` before generating new distributions.
- **PRJ-022**: MUST generate GitHub release assets from the `dist/` artifact set present in the release workflow workspace.
- **PRJ-023**: MUST publish the `dist/` artifact set present in the release workflow workspace to PyPI without executing any build.

### 2.2 Project Constraints

- **CTN-001**: MUST declare `Francesco Rolando` as the package author in `pyproject.toml`.
- **CTN-002**: MUST declare `Agent skills and prompts` as the package description in `pyproject.toml`.
- **CTN-003**: MUST use `cli-skills` as the program name and `cli_skills` as the source package directory.
- **CTN-004**: MUST use `Ogekuri` as the GitHub repository owner.
- **CTN-005**: MUST use `CLI-Skills` as the GitHub repository name.
- **CTN-006**: MUST use a hardcoded HTTP/HTTPS timeout of 2 seconds for release checks.
- **CTN-007**: MUST use a hardcoded standard idle delay of 3600 seconds.
- **CTN-008**: MUST use a hardcoded negative-outcome idle delay of 86400 seconds.
- **CTN-010**: MUST pin every GitHub Action referenced by `.github/workflows/release-pypi.yml` to a major version whose runtime is Node24 or later.

## 3. Requirements

### 3.1 Design and Implementation

- **DES-008**: MUST configure `pyproject.toml` to include all files needed for operation in the package generated by `.github/workflows/release-pypi.yml`.
- **DES-009**: MUST store release-check cache data at `$HOME/.cache/cli-skills/check_version_idle-time.json`.
- **DES-010**: MUST store the last successful check timestamp as an epoch value in the JSON cache.
- **DES-011**: MUST store the last successful check timestamp in human-readable form in the JSON cache.
- **DES-012**: MUST store the idle-time expiration timestamp as an epoch value in the JSON cache.
- **DES-013**: MUST store the idle-time expiration timestamp in human-readable form in the JSON cache.
- **DES-014**: MUST author every skill in English.
- **DES-015**: MUST write and optimize every skill for LLM agents following the guidance in `src/resources/skills/prompt-skill-architect/SKILL.md`.
- **DES-016**: MUST load `src/resources/skills/prompt-skill-architect/SKILL.md` into context before creating, verifying, or modifying any skill.
- **DES-017**: MUST represent each skill as a directory containing a `SKILL.md` file and related files.
- **DES-018**: MUST begin every `SKILL.md` with YAML frontmatter declaring a double-quoted `name` tag matching the skill name.
- **DES-019**: MUST declare a double-quoted `description` tag in every `SKILL.md` frontmatter with LLM-oriented agentic wording stating capability and use triggers.
- **DES-218**: MUST declare a double-quoted `argument-hint` tag in every `SKILL.md` frontmatter providing a concise human-readable description of the skill function.
- **DES-219**: MUST declare a double-quoted `version` tag in every `SKILL.md` frontmatter formatted as `x.y.z` and matching the current `cli-skills` package version.
- **DES-220**: MUST declare a folded multi-line `usage: >` tag in every `SKILL.md` frontmatter describing skill invocation and usage in LLM-oriented agentic language.
- **DES-020**: MUST include the `src/resources` directory tree in the `cli-skills` distribution package as the `cli_skills/resources` package path, without a top-level `resources` package.
- **DES-021**: MUST maintain a JSON manifest file under `src/resources` listing every skill in the `src/resources` folders and subfolders.
- **DES-022**: MUST record for each manifest entry the file path relative to `src/resources`.
- **DES-023**: MUST record for each manifest entry the skill `name` from its frontmatter.
- **DES-024**: MUST record for each manifest entry the skill `description` as an exact string match of its frontmatter `description`.
- **DES-047**: MUST store user configuration in `$HOME/.config/cli-skills/config.json` as a JSON object.
- **DES-048**: MUST store enabled CLI names as a JSON array under the `enabled` key in the user configuration.
- **DES-049**: MUST implement one CLI adapter per supported CLI in a dedicated module exposing skill destinations.
- **DES-050**: MUST resolve `pi` skills to `$HOME/.pi/agent/skills`.
- **DES-051**: MUST resolve `openclaw` skills to `$HOME/.openclaw/workspace/skills`.
- **DES-052**: MUST resolve `codex` skills to `$HOME/.codex/skills`.
- **DES-053**: MUST resolve `antigravity` skills to `$HOME/.gemini/config/skills`.
- **DES-054**: MUST resolve `claude` skills to `$HOME/.claude/skills`.
- **DES-090**: MUST resolve `opencode` skills to `$HOME/.config/opencode/skills`.
- **DES-091**: MUST resolve `copilot` skills to `$HOME/.copilot/skills`.
- **DES-237**: MUST resolve `mistral-vibe` skills to `$HOME/.vibe/skills`.
- **DES-238**: MUST register a `mistral-vibe` adapter as a supported CLI so `enable`, `disable`, and `Global:enabled` accept `mistral-vibe`.
- **DES-055**: MUST install each manifest skill directory as a subdirectory named after its source directory under the adapter skills directory.
- **DES-056**: MUST overwrite existing destination files with packaged skill file contents during installation.
- **DES-057**: MUST delete destination files inside an installed skill directory when absent from the packaged skill directory.
- **DES-058**: MUST preserve destination files outside skill directories managed by the current installation.
- **DES-062**: MUST install only skills listed in the `src/resources` manifest.
- **DES-063**: MUST create missing destination directories before copying skill files.
- **DES-064**: MUST continue installation for remaining enabled CLIs after an adapter installation failure.
- **DES-065**: MUST implement the `show` report in a dedicated `src/cli_skills/show.py` module exposing table rendering and a home-directory override.
- **DES-066**: MUST render every `show` table with rounded box-drawing borders `╭ ╮ ╰ ╯`, connectors `─ │ ┬ ┴`, the double-line header separator `╞ ═ ╪ ╡`, and word-wrapped cell content.
- **DES-067**: MUST organize every skill support file under exactly one canonical subdirectory: `scripts`, `references`, `assets`, or `images`, and MUST allow only `SKILL.md` and `DEBUG.md` as skill-root files.
- **DES-068**: MUST place shell and Python scripts for a skill under its `scripts` subdirectory.
- **DES-069**: MUST place Markdown support files for a skill under its `references` subdirectory.
- **DES-070**: MUST place images referenced by Markdown files under `references/images` within the skill directory.
- **DES-071**: MUST place data and configuration files for a skill under its `assets` subdirectory.
- **DES-072**: MUST place vector or raster images referenced by `SKILL.md` under the skill `images` subdirectory.
- **DES-073**: MUST reject a bundled skill whose layout violates DES-067 through DES-072 during catalog generation.
- **DES-077**: MUST verify the CTN-010 constraint through a unit test that parses `.github/workflows/release-pypi.yml` and validates every referenced action version.
- **DES-078**: MUST keep the attestation, changelog, and GitHub-release steps in `release-pypi.yml` for tagged versions on every branch, without any build step.
- **DES-079**: MUST publish the `dist/` distributions present in the release workflow workspace to PyPI with `pypa/gh-action-pypi-publish` using OIDC `id-token: write` and no API token, only on `master`.
- **DES-080**: MUST declare PyPI-compliant package metadata in `pyproject.toml`, including the PEP 639 SPDX license expression and project URLs.
- **DES-082**: MUST accept `--dev` and `--develop` only as suffixes of `--upgrade`, selecting the latest GitHub release regardless of its branch.
- **DES-084**: MUST invoke `scripts/build.sh --output-dir <temporary directory outside the repository>` from `scripts/pre-release-check.sh` to generate and validate the sdist and wheel entirely outside `dist/`.
- **DES-085**: MUST validate the built distributions with `twine check` in `scripts/pre-release-check.sh`.
- **DES-086**: MUST run the unit-test suite through the project-defined uv test command in `scripts/pre-release-check.sh`.
- **DES-087**: MUST remove every build and test artifact created by `scripts/pre-release-check.sh`, including the temporary release output directory, `build/`, egg-info directories, and `__pycache__` directories, on success and failure.
- **DES-089**: MUST document in the help template only user-facing usage of the listed commands, without internal-implementation details or legacy-support references.
- **DES-092**: MUST print every supported-CLI list, including `show` tables and diagnostics, in alphabetical order.
- **DES-094**: MUST make `prompt-skill-architect` select artifact profiles using evidenced host loading, authority, directory scope, lifecycle, persistence, and orchestration ownership.
- **DES-095**: MUST make `prompt-skill-architect` preserve exact template tokens and output invariants while validating substitutions with synthetic normal, empty, malformed, delimiter-containing, and quoted values.
- **DES-096**: MUST make `prompt-skill-architect` require linear shell instructions with validated literal arguments, correct quoting, and explicit option termination for hyphen-prefixed `rg` and `git grep` patterns.
- **DES-097**: MUST make `prompt-skill-architect` verify actual resource dependencies within authorized path boundaries while distinguishing labeled example paths from dependencies.
- **DES-098**: MUST make `prompt-skill-architect` record a finite correction budget before verification and report residual blockers when that budget expires.
- **DES-099**: MUST make `prompt-skill-architect` record case identifiers, inputs, expected and forbidden behavior, methods, observations, results, and evidence for applicable acceptance cases.
- **DES-100**: MUST make `prompt-skill-architect` distinguish repository packaging constraints from portable conventions and treat size recommendations as review triggers rather than universal host validity limits.
- **DES-101**: MUST declare the `skills` console-script entry point in the `pyproject.toml` `[project.scripts]` table bound to the same application entry point as `cli-skills`.
- **DES-102**: MUST make the `skills` executable accept the same commands and options as `cli-skills` and produce identical output and exit codes.
- **DES-103**: MUST specify the `--force --reinstall --refresh` uv tool install options appended when the auxiliary `--force` option accompanies `--upgrade`.
- **DES-104**: MUST define one canonical configuration schema in `src/cli_skills/schema.py` that drives path resolution, typed validation, defaults, display, and help generation.
- **DES-105**: MUST expose configuration inspection through `--print [Path]`, `--info [Path]`, and `--print-raw` and configuration mutation through `--set Path Value` and `--unset Path` only.
- **DES-106**: MUST expose configuration read access through `--get Path` and MUST NOT introduce alternate mutation flags, while unrelated business-logic commands remain unchanged.
- **DES-107**: MUST define case-sensitive colon-separated canonical paths rooted at the `Global` section, which maps to the `$HOME/.config/cli-skills/config.json` root object.
- **DES-108**: MUST expose the `enabled` key as `Global:enabled`, an array of unique supported CLI names whose schema default is `[]`.
- **DES-109**: MUST resolve every path token against the schema and MUST reject unknown sections, unknown keys, unknown operations, and malformed indices with exit code 1.
- **DES-110**: MUST treat `append`, `+`, and `insert` as array-only operations and MUST reject them as `--get`, `--print`, or `--info` targets.
- **DES-111**: MUST create missing global configuration directories and initialize the configuration file from schema defaults before executing any configuration command.
- **DES-112**: MUST validate the entire resulting configuration against the canonical schema before writing any `--set` or `--unset` result.
- **DES-113**: MUST persist `--set` and `--unset` results through a same-directory temporary file with flush, fsync, atomic replacement, and preserved file mode.
- **DES-114**: MUST leave the stored configuration unchanged when any `--set` or `--unset` operation fails.
- **DES-115**: MUST emit `--get` output as one JSON value without labels, tree decoration, confirmations, or extra prose.
- **DES-116**: MUST emit `--print-raw` as the unmodified on-disk bytes of the global configuration file.
- **DES-117**: MUST write successful configuration command output to stdout and every configuration diagnostic to stderr with exit status 1 on failure.
- **DES-118**: MUST implement one deterministic tree renderer in `src/cli_skills/render.py` shared by `--print` and `--info` using `├── `, `└── `, and four-character ancestor segments.
- **DES-119**: MUST render metadata and tables as attached detail lines that never carry structural markers and reuse the owning node detail prefix.
- **DES-120**: MUST render every table through one formatter computing column widths from Unicode display width with one padding space per side and aligned borders.
- **DES-195**: MUST render every program-generated table with rounded corner borders `╭ ╮ ╰ ╯` and single-line connectors from `─ │ ┬ ┴ ├ ┼ ┤` on its frame.
- **DES-196**: MUST render the header separator row of every program-generated table as a double line built from the separator characters `═ ╤ ╧ ╞ ╪ ╡`.
- **DES-121**: MUST render an empty array without a table as an attached hint containing a complete, schema-valid `--set` command.
- **DES-122**: MUST render `--print` leaves as `token = <JSON value> (default)` or `token = <JSON value> (custom | default: <JSON default>)`.
- **DES-123**: MUST attach an `Idx | Value` table with contiguous zero-based indices to every non-empty array parameter rendered by `--print`.
- **DES-124**: MUST render `--print` selection parameters with an attached `Sel | Value` table containing exactly one active `[*]` row.
- **DES-125**: MUST render `--info` parameter headings as `token - [Type: constraints] description` followed by attached default, command, and allowed-value details.
- **DES-126**: MUST render `--info` sections with a `[Path: <canonical path>]` badge and a `Reset block` command detail preceding their children.
- **DES-127**: MUST render a requested subtree with the requested node as the marker-free root and without synthetic ancestors or dangling vertical columns.
- **DES-128**: MUST advertise `--unset` only for schema values declaring a default and MUST reject reset of required values without defaults.
- **DES-129**: MUST shell-quote every published command example and MUST keep single-item array arguments distinct from whole-array JSON arguments.
- **DES-130**: MUST list the configuration commands in the full help template and in command-specific help.
- **DES-131**: MUST keep `enable` and `disable` persisting the shared `Global:enabled` array through the canonical configuration store.
- **DES-132**: MUST store and display configuration values in plain text without masking for `--print`, `--print-raw`, and `--get`.
- **DES-133**: MUST emit all configuration identifiers, descriptions, help text, confirmations, and diagnostics in English.
- **DES-134**: MUST reject read, update, and delete indices outside `0 <= Idx < length` and insert indices outside `0 <= Idx <= length` with a diagnostic naming the path, index, and valid range.
- **DES-135**: MUST append at index `length`, shift later items right on insert, and compact later items left on delete.
- **DES-136**: MUST resolve the repository root in `scripts/build.sh` and `scripts/pre-release-check.sh` from the script location, independent of the invocation directory and of spaces in paths.
- **DES-137**: MUST validate the executables required by each script before its first build or check phase and MUST exit with code 1 naming every missing executable.
- **DES-138**: MUST build the sdist and wheel in `scripts/build.sh` with `uv run --frozen --with build python -m build` using a uv project environment outside the repository tree.
- **DES-139**: MUST build into a staging directory `dist/.cli-skills-build.*` created inside `dist/`, so that publication is a same-filesystem rename.
- **DES-140**: MUST require exactly one sdist and exactly one wheel in the staging directory and MUST exit with code 1 when the count differs.
- **DES-141**: MUST test the archive integrity of every staged sdist and wheel before publication and MUST exit with code 1 on any unreadable or corrupt archive.
- **DES-142**: MUST remove every `*.tar.gz`, `*.whl`, and `.cli-skills-build.*` entry from the release output directory before publication, independently of distribution name and version.
- **DES-143**: MUST confine every release output removal to entries inside the release output directory and MUST NOT remove or modify any path outside it.
- **DES-144**: MUST publish the sdist and wheel into `dist/` only after all staged validations succeed, and MUST remove already published new files when publication fails.
- **DES-147**: MUST remove every intermediate artifact created by the build, including `build/`, `*.egg-info` under `src/`, and `__pycache__` under `src/` and `tests/`, on success and failure using an EXIT trap.
- **DES-148**: MUST accept the `--clean` option in `scripts/build.sh` to empty the release output directory while preserving the directory, and MUST exit with code 0 on success.
- **DES-149**: MUST reject unsupported arguments with exit code 2 and a usage diagnostic in `scripts/build.sh` and `scripts/pre-release-check.sh`.
- **DES-150**: MUST print the names and SHA-256 digests of the published artifacts in `scripts/build.sh` after successful publication.
- **DES-151**: MUST exit `scripts/build.sh` with a nonzero status and MUST NOT print a success summary when any mandatory build phase fails.
- **DES-152**: MUST refuse to start `scripts/pre-release-check.sh` when a `build/` entry exists in the repository root, leaving it unmodified.
- **DES-153**: MUST validate the existence of `pyproject.toml`, `uv.lock`, `.github/workflows/release-pypi.yml`, `src/cli_skills`, and `tests` before the first check phase, exiting with code 1 when any is missing.
- **DES-154**: MUST verify lockfile consistency with `uv lock --check` in `scripts/pre-release-check.sh` as the dependency-integrity phase.
- **DES-155**: MUST check shell syntax with `bash -n` for every `scripts/*.sh` file and Python syntax with `ast.parse` for every `src` and `tests` Python file in `scripts/pre-release-check.sh`.
- **DES-156**: MUST parse `pyproject.toml` with `tomllib` and MUST verify that the sdist and wheel versions equal `project.version`.
- **DES-157**: MUST verify that the wheel contains `cli_skills/__main__.py` and every file under `src/resources` at path `cli_skills/resources/<relative path>`, including the manifest-listed skill files.
- **DES-158**: MUST verify that the wheel `entry_points.txt` declares the `cli-skills` and `skills` console scripts bound to `cli_skills.core:main`.
- **DES-159**: MUST verify that the sdist contains `pyproject.toml`, `README.md`, `LICENSE`, `src/cli_skills/core.py`, and `src/resources/manifest.json`.
- **DES-161**: MUST run the complete unit-test suite with `uv run python -m unittest discover -s tests` before building distributions in `scripts/pre-release-check.sh`.
- **DES-162**: MUST compare the final `git status --porcelain --untracked-files=all --ignored` output and the tracked staged and unstaged diffs with their pre-run snapshots, and MUST exit with code 1 on mismatch.
- **DES-163**: MUST register the `scripts/pre-release-check.sh` cleanup in an EXIT trap so cleanup runs on success, failure, and INT, TERM, or HUP interruption.
- **DES-164**: MUST preserve the original failing exit status when cleanup succeeds, and MUST exit with a nonzero status when cleanup fails after passing checks.
- **DES-165**: MUST print the failing phase name and exit status on failure, and MUST print a PASS summary only when every check and the cleanup succeed.
- **DES-166**: MUST NOT invoke destructive Git commands such as `git clean`, `git reset`, `git checkout`, or `git stash` in `scripts/build.sh` or `scripts/pre-release-check.sh`.
- **DES-167**: MUST remove untracked `__pycache__` and `*.egg-info` directories under `src/` and `tests/` before the pre-run snapshot, refusing when any such path is tracked by Git.
- **DES-168**: MUST re-include `dist/` and `dist/**/*` in `.gitignore` after the general exclusion rules and MUST NOT contain any rule explicitly targeting `dist/` or its entries after that re-inclusion.
- **DES-170**: MUST keep the general `/*`, `*.*`, and `*/**` exclusion rules and every other `.gitignore` exclusion and re-inclusion rule not targeting `dist/` in effect.
- **DES-171**: MUST accept `--output-dir <path>` in `scripts/build.sh`, optionally combined with `--clean`, selecting the release output directory; `dist/` in DES-139 through DES-150 denotes this directory, defaulting to `dist/`.
- **DES-172**: MUST require an absolute `--output-dir` path in `scripts/build.sh` and reject any other value with exit code 2 and a usage diagnostic.
- **DES-173**: MUST NOT read, verify, create, modify, or remove any `dist/` entry in `scripts/pre-release-check.sh`.
- **DES-174**: MUST verify the `dist/` re-inclusion rules and the absence of `dist/`-targeting exclusion rules through a unit test that parses `.gitignore`.
- **DES-175**: MUST verify the `--output-dir` argument contract of `scripts/build.sh` through a unit test that statically checks its argument parser.
- **DES-186**: MUST remove the repository-root `build/` entry, every `*.egg-info` directory under `src/`, and every `__pycache__` directory under `src/` and `tests/` before the build phase.
- **DES-187**: MUST remove the staging directory and the temporary uv project environment on success and failure using the EXIT trap.
- **DES-188**: MUST verify the pre-build and post-build cleanup patterns of `scripts/build.sh` through a unit test that statically checks the script text.
- **DES-189**: MUST execute no build command and MUST NOT invoke `scripts/build.sh` in `release-pypi.yml`.
- **DES-190**: MUST NOT invoke `scripts/pre-release-check.sh` in `release-pypi.yml`.
- **DES-191**: MUST NOT execute build-preparatory toolchain setup or unit-test steps in `release-pypi.yml`.
- **DES-192**: MUST verify that the release workflow `dist/` contains exactly one sdist and one wheel embedding `project.version` before attestation, release, and PyPI publication.
- **DES-193**: MUST verify the release-workflow artifact reuse and the absence of build, `scripts/build.sh`, `scripts/pre-release-check.sh`, and build-preparatory steps through a unit test that parses `release-pypi.yml`.
- **DES-198**: MUST verify through a unit test that `scripts/pre-release-check.sh` performs no `dist/` filesystem operation and builds into a temporary directory outside the repository.
- **DES-199**: MUST remove files, directories, and symbolic links inside the release output directory without filtering by entry name, type, or version.
- **DES-200**: MUST render the `install` summary table titled `Installation Status` with columns `Type`, `Name`, `CLI`, `Enabled`, and `Installed`.
- **DES-201**: MUST run `cli-usereq static-check --prj-base <repository root> >/dev/null` as a dedicated static source-check phase placed after the preflight phase and before the first build phase of `scripts/pre-release-check.sh`.
- **DES-202**: MUST validate the `cli-usereq` executable in PATH before the static source-check phase and MUST exit with code 1 naming it when missing.
- **DES-203**: MUST package every bundled skill with a `DEBUG.md` file at its skill root holding that skill's debug instructions overlay.
- **DES-204**: MUST leave the `DEBUG.md` placeholder empty for bundled skills that declare no debug instructions.
- **DES-205**: MUST make `eatspot-discovery` route every Google Maps data operation through exactly one of the 21 `mcp-google-api` MCP server tools declared in its tool coverage map.
- **DES-206**: MUST make `eatspot-discovery` treat values as API-verified only when returned by executed authenticated tool calls and MUST forbid fabricated, simulated, or reconstructed data presented as API-verified.
- **DES-207**: MUST make `eatspot-discovery` operate in `API_VERIFIED` mode only after an executed tool call, otherwise in `MCP_SERVER_UNAVAILABLE` mode, without fallback data sources.
- **DES-208**: MUST make `eatspot-discovery` derive the cumulative `priceLevels` filter from the budget: 10-29 EUR inexpensive, 30-49 EUR moderate, 50-69 EUR expensive, 70 EUR or more very expensive.
- **DES-209**: MUST make `eatspot-discovery` assign quality grades A through E from rating and review-count thresholds A 4.5/500, B 4.5/300, C 4.3/300, D 4.3/100, E 4.1/100.
- **DES-210**: MUST make `eatspot-discovery` classify venue categories exclusively from `primary_type` and `types`, keeping raw values distinct from interpreted categories.
- **DES-211**: MUST make `eatspot-discovery` verify opening hours against the meal windows breakfast 07:00-11:00, lunch 12:00-15:00, and dinner 19:00-23:00.
- **DES-212**: MUST make `eatspot-discovery` enforce maximum distances of 3 km on foot, 10 km nearby by vehicle, and 20 km extended area, overridden only by an explicitly requested distance.
- **DES-213**: MUST make `eatspot-discovery` search grades A through E progressively with new queries per grade, stopping at five fully validated results, deduplicating by `place_id`.
- **DES-214**: MUST make `eatspot-discovery` preserve raw Places API payloads unmodified and store interpreted values in separately marked fields.
- **DES-215**: MUST make `eatspot-discovery` emit search summary, validated venues, and notes sections, publishing only fully validated results.
- **DES-216**: MUST make `eatspot-discovery` define debug output exclusively through the DEBUG overlay appended at install time, emitting no debug section when the overlay is absent.
- **DES-217**: MUST provide one canonical algorithm building the debug-appended `SKILL.md` content shared by installation and installation-status comparison.
- **DES-221**: MUST parse YAML frontmatter in `src/cli_skills/catalog.py` supporting double-quoted scalars and folded multi-line `usage: >` blocks without treating indented block lines as keys.
- **DES-222**: MUST reject any bundled skill whose `SKILL.md` frontmatter omits `name`, `description`, `argument-hint`, `version`, or `usage`, or carries a non-semver `version`, during catalog generation.
- **DES-223**: MUST configure a `ver_rules` entry in `.galias.conf` targeting `src/resources/skills/**/SKILL.md` to detect and update only the YAML frontmatter `version` tag during releases.
- **DES-224**: MUST verify bundled skill YAML frontmatter tags, package-version synchronization, and `.galias.conf` `ver_rules` frontmatter version matching through unit tests.
- **DES-225**: MUST expose `Global:pushover-token` (`String`, default `""`), `Global:pushover-user` (`String`, default `""`), and `Global:pushover-priority` (`Integer` in `-2..2`, default `0`) in `src/cli_skills/schema.py` in canonical order after `enabled`.
- **DES-226**: MUST validate integer range bounds on schema nodes so `Global:pushover-priority` accepts only integers from `-2` to `2` inclusive and rejects booleans, floats, strings, and out-of-range values.
- **DES-227**: MUST normalize and preserve every canonical `Global` key in `src/cli_skills/settings.py:load_config`, defaulting omitted Pushover keys on legacy files without losing keys during `enable` or `disable`.
- **DES-228**: MUST implement the Pushover client in `src/cli_skills/pushover.py` using only Python standard-library `urllib` modules without adding third-party runtime dependencies.
- **DES-229**: MUST send Pushover notifications via HTTPS `POST` to `https://api.pushover.net/1/messages.json` with `application/x-www-form-urlencoded; charset=utf-8`, `Accept: application/json`, `User-Agent: cli-skills/<version>`, a 10-second timeout, and no automatic retries.
- **DES-230**: MUST bundle `pushover-notify` under `src/resources/skills/pushover-notify/` containing `SKILL.md`, an empty `DEBUG.md` placeholder, and a synchronized entry in `src/resources/manifest.json`.
- **DES-231**: MUST declare in `pushover-notify` `SKILL.md` frontmatter and instructions exclusive mandatory activation at agentic stop boundaries before user prompts, approvals, or workflow termination, forbidding activation during intermediate autonomous steps.
- **DES-232**: MUST document in `pushover-notify` `SKILL.md` both supported invocation forms: `cli-skills pushover '<title>' '<message>'` using `Global:pushover-priority` and `cli-skills pushover '<title>' '<message>' <priority>` with an integer priority in `-2..2`.
- **DES-233**: MUST enforce in `pushover-notify` `SKILL.md` non-blank titles of 1–250 characters, non-blank messages of 1–1024 characters, and linear single-quoted shell invocation without command substitution, variable expansion, or chaining.
- **DES-234**: MUST enforce in `pushover-notify` `SKILL.md` zero credential inspection or secret disclosure in notifications and reserve emergency priority `2` exclusively for critical emergencies requiring acknowledgment.
- **DES-235**: MUST specify in `pushover-notify` `SKILL.md` single-attempt delivery without retrying exit code 1, at most one retry after fixing exit code 2 argument errors, and non-blocking failure reporting during user handoff.
- **DES-236**: MUST verify `pushover-notify` frontmatter, `.galias.conf` version matching, manifest sync, empty `DEBUG.md`, plain and `--enable-skills-debug` install, `show`, uninstall, and operative contract invariants via unit tests.

Canonical skill support layout; support subdirectories are optional and `SKILL.md` plus `DEBUG.md` are the only files at the skill root:

```text
<skill-name>/
├── SKILL.md
├── DEBUG.md
├── scripts/
│   └── <script-name>.sh
├── references/
│   ├── images/
│   │   └── <picture-name>.png
│   └── <reference-template-name>.md
├── images/
│   └── <picture-name>.svg
└── assets/
    └── <data-or-configuration-name>.json
```

### 3.2 Functions

- **REQ-001**: MUST perform the automatic release-check decision before parsing incoming parameters.
- **REQ-002**: MUST perform an HTTP request to `https://pypi.org/pypi/cli-skills/json` when the cache file does not exist.
- **REQ-003**: MUST perform a release-check request when the cached idle-time has expired.
- **REQ-004**: MUST skip the automatic request while the cached idle-time has not expired, except for forced version checks.
- **REQ-005**: MUST force a release-check request for `--ver` or `--version` regardless of cache contents or idle delay.
- **REQ-006**: MUST print a `Current Installed : <version>` line for `--ver` and `--version` reporting the installed version.
- **REQ-007**: MUST print the full English help template below when invoked without parameters.
- **REQ-008**: MUST print the full English help template below when invoked with `--help` alone.
- **REQ-009**: MUST provide command-specific help when `--help` is requested for a specific command.
- **REQ-010**: MUST execute `uv tool install cli-skills` for `--upgrade` on Linux.
- **REQ-011**: MUST NOT execute the upgrade command for `--upgrade` on non-Linux operating systems.
- **REQ-012**: MUST print a warning and the manual upgrade command for `--upgrade` on non-Linux operating systems.
- **REQ-013**: MUST execute `uv tool uninstall cli-skills` for `--uninstall` on Linux.
- **REQ-014**: MUST NOT execute the uninstall command for `--uninstall` on non-Linux operating systems.
- **REQ-015**: MUST print a warning and the manual uninstall command for `--uninstall` on non-Linux operating systems.
- **REQ-016**: MUST print a bright-green message identifying the available and installed versions when a newer version is found.
- **REQ-017**: MUST create or update the cache with an expiration 3600 seconds after a successful check that finds a newer version.
- **REQ-018**: MUST print a bright-red message identifying the error when a release check fails.
- **REQ-019**: MUST create or update the cache with an expiration 86400 seconds after a failed or negative check.
- **REQ-020**: MUST treat HTTP errors, including 429 and 503, as failed release checks.
- **REQ-021**: MUST preserve the last successful check timestamps in the cache after a failed check when prior successful timestamps exist.
- **REQ-022**: MUST use null for the last successful check timestamps after a failed check when no successful check has been recorded.
- **REQ-023**: MUST record the successful check time in both successful timestamp fields when a release check succeeds.
- **REQ-024**: MUST persist the CLI name in the enabled configuration when invoked as `enable <cli name>`.
- **REQ-025**: MUST remove the CLI name from the enabled configuration when invoked as `disable <cli name>`.
- **REQ-026**: MUST reject an unsupported `<cli name>` for `enable` or `disable` with an error message and exit code 2.
- **REQ-027**: MUST print a confirmation message after processing `enable <cli name>` or `disable <cli name>`.
- **REQ-028**: MUST treat repeated `enable` or `disable` of the same CLI as a successful no-op.
- **REQ-029**: MUST install skills for every enabled CLI when invoked as `install`.
- **REQ-030**: MUST print an `Installation Status` summary table with one row per manifest skill and enabled CLI when invoked as `install`.
- **REQ-031**: MUST print an informational message and exit with code 0 when `install` finds no enabled CLI.
- **REQ-032**: MUST print an error and exit with code 1 when any enabled CLI installation fails.
- **REQ-033**: MUST provide command-specific help for `enable`, `disable`, `install`, and `uninstall` when invoked as `<command> --help`.
- **REQ-034**: MUST print the full help template containing `enable`, `disable`, `install`, `uninstall`, `show`, and `pushover` when invoked without parameters or with `--help` alone.
- **REQ-035**: MUST terminate installation for a CLI with an error when a manifest-listed source path is missing.
- **REQ-036**: MUST provide command-specific help for `show` when invoked as `show --help`.
- **REQ-037**: MUST print every manifest skill as a table when invoked as `show`.
- **REQ-038**: MUST print a CLI configuration table listing every supported CLI with its enabled state and skills path relative to the user home directory when invoked as `show`.
- **REQ-039**: MUST print an installation status table with one row per packaged skill and enabled CLI when invoked as `show`.
- **REQ-040**: MUST report each installation status row by scanning the CLI destination directories and comparing packaged paths and file contents.
- **REQ-042**: MUST print the complete `show` report and exit with code 0 when invoked as `show`.
- **REQ-043**: MUST execute `cli-skills install` as a child process after an `--upgrade` command with or without `--dev` succeeds when the enabled configuration contains at least one CLI.
- **REQ-044**: MUST NOT execute `cli-skills install` for `--upgrade` when the enabled configuration contains no CLI.
- **REQ-045**: MUST NOT execute `cli-skills install` for `--upgrade` when the upgrade command fails or is not executed.
- **REQ-046**: MUST return the `cli-skills install` exit code as the `--upgrade` exit code when `cli-skills install` executes.
- **REQ-047**: MUST remove manifest skills for every enabled CLI when invoked as `uninstall`.
- **REQ-048**: MUST delete each enabled CLI skill directory named after a manifest skill directory during `uninstall`.
- **REQ-051**: MUST preserve destination files outside manifest skill directories during `uninstall`.
- **REQ-052**: MUST treat a missing destination skill directory as removed during `uninstall`.
- **REQ-053**: MUST continue uninstallation for the remaining enabled CLIs after one CLI uninstallation fails.
- **REQ-054**: MUST print the removed skill count for each CLI processed by `uninstall`.
- **REQ-055**: MUST print an informational message and exit with code 0 when `uninstall` finds no enabled CLI.
- **REQ-056**: MUST print an error and exit with code 1 when any enabled CLI uninstallation fails.
- **REQ-057**: MUST mark each `install` summary table row `OK` when the skill installation succeeds and `FAILED` when it fails.
- **REQ-058**: MUST surface the chained `cli-skills install` report as visible `--upgrade` output when the upgrade command and the chained installation both succeed.
- **REQ-059**: MUST compare the installed version against the PyPI latest version for the automatic release-check outcome.
- **REQ-060**: MUST print a `Latest @ PyPI : <version>` line for `--ver` and `--version` reporting the newest PyPI version.
- **REQ-061**: MUST print a `Latest @ GitHub : <version>` line for `--ver` and `--version` reporting the newest GitHub release as `x.y.z`.
- **REQ-062**: MUST report on the `Latest @ GitHub` line the same release that `--upgrade` with `--dev` installs.
- **REQ-063**: MUST execute `uv tool install cli-skills --from git+https://github.com/Ogekuri/CLI-Skills.git` for `--upgrade --dev` and `--upgrade --develop` on Linux.
- **REQ-064**: MUST treat `--dev`, `--develop`, or `--force` without `--upgrade` as an unknown command with exit code 2.
- **REQ-065**: MUST treat `--help` before a command name, or `--dev`, `--develop`, or `--force` before `--upgrade`, as an unknown command with exit code 2.
- **REQ-066**: MUST print a `Latest @ GitHub : unknown (<reason>)` line for `--ver` and `--version` when the GitHub latest-release request fails, with `<reason>` identifying the actual error.
- **REQ-067**: MUST execute `uv tool install cli-skills --force --reinstall --refresh` for `--upgrade --force` on Linux.
- **REQ-068**: MUST execute `uv tool install cli-skills --force --reinstall --refresh --from git+https://github.com/Ogekuri/CLI-Skills.git` for `--upgrade` with `--dev` or `--develop` and `--force` on Linux.
- **REQ-069**: MUST print the manual upgrade command including the selected `--force` options for `--upgrade --force` on non-Linux operating systems.
- **REQ-070**: MUST left-justify the `Current Installed`, `Latest @ PyPI`, and `Latest @ GitHub` labels to a common width followed by `: ` so colons and version values align vertically.
- **REQ-071**: MUST print a `Latest @ PyPI : unavailable (<reason>)` line for `--ver` and `--version` when the PyPI latest-version request fails, with `<reason>` identifying the actual error.
- **REQ-078**: MUST accept `--enable-skills-debug` only as an option following the `install` command.
- **REQ-079**: MUST treat `--enable-skills-debug` outside the `install` command as an unknown command with exit code 2.
- **REQ-080**: MUST exclude packaged `DEBUG.md` files from installed skill directories when `install` runs without `--enable-skills-debug`.
- **REQ-081**: MUST append the packaged `DEBUG.md` content to the installed `SKILL.md`, writing no separate destination `DEBUG.md`, when `install` runs with `--enable-skills-debug`.
- **REQ-082**: MUST report installation status `OK` when the installed `SKILL.md` matches the packaged `SKILL.md` or its debug-appended variant.
- **REQ-083**: MUST send a Pushover notification using `Global:pushover-priority` when invoked as `pushover <title> <message>` and override that priority when invoked as `pushover <title> <message> <priority>`.
- **REQ-084**: MUST provide command-specific help for `pushover` and exit with code 0 when invoked as `pushover --help`.
- **REQ-085**: MUST reject `pushover` invocations with invalid argument count, empty or overlong title (>250) or message (>1024), or invalid priority outside `-2..2` with stderr diagnostics, exit code 2, and no HTTP call.
- **REQ-086**: MUST fail with exit code 1, no HTTP call, and a stderr diagnostic naming `--set Global:pushover-token` or `--set Global:pushover-user` when either credential is empty or configuration is invalid.
- **REQ-087**: MUST include `retry=60` and `expire=1800` in the Pushover POST payload whenever effective priority is `2` and display the returned `receipt` on success.
- **REQ-088**: MUST print a confirmation containing the returned `request` identifier to stdout and exit with code 0 when Pushover returns HTTP 200 with JSON `status` equal to `1`.
- **REQ-089**: MUST report API `errors` or transport, timeout, HTTP, and JSON failures to stderr without retrying and without exposing `token` or `user`, exiting with code 1.

Full help template: substitute the installed version for `x.y.z`; retain all other text and spacing.

```text
Usage: cli-skills [command] [options] (x.y.z)

Management Commands:
  --upgrade   - Upgrade cli-skills on Linux; print manual command elsewhere.
  --uninstall - Uninstall cli-skills on Linux; print manual command elsewhere.
  --ver       - Print the cli-skills version.
  --version   - Print the cli-skills version.
  --dev       - With --upgrade, install the latest GitHub release instead of PyPI.
  --force     - With --upgrade, force download and complete reinstallation.
  --help      - Print the full help screen or the help text of a specific command.

Installation Commands:
  enable <cli name>  - Enable skill installation for a supported CLI.
  disable <cli name> - Disable skill installation for a supported CLI.
  install            - Install skills for every enabled CLI; with --enable-skills-debug, append packaged DEBUG.md overlays to the installed SKILL.md.
  uninstall          - Remove installed skills for every enabled CLI.

Reporting Commands:
  show               - Show packaged resources, CLI configuration, and installation status.

Configuration Commands:
  --print [<path>]     - Print the configuration tree or a configuration subtree.
  --info [<path>]      - Print the configuration schema reference or a schema subtree.
  --print-raw          - Print the raw configuration JSON file bytes.
  --get <path>         - Print the JSON value stored at a canonical configuration path.
  --set <path> <value> - Set a canonical configuration path to a value.
  --unset <path>       - Reset or remove a canonical configuration path.

Commands:
  pushover <title> <message> [<priority>] - Send a Pushover notification message.
```

## 4. Test Requirements

- **REQ-072**: MUST verify `--print` and `--info` output against exact golden strings covering root, sibling, nested, and detail-prefix permutations.
- **REQ-073**: MUST verify emitted tree topology through a structural validator checking markers, sibling order, detail prefixes, and `[Path: ...]` badges.
- **REQ-074**: MUST verify table rectangularity and aligned borders for every rendered table, including wide characters and escaped newlines.
- **REQ-075**: MUST verify `--get`, `--set`, `--unset`, `--print`, `--info`, and `--print-raw` behavior, exit codes, stream separation, and failure atomicity.
- **REQ-076**: MUST verify every published command example is shell-parseable and resolves to a schema-valid canonical path.
- **REQ-077**: MUST NOT print any message when a release check finds no newer version.
