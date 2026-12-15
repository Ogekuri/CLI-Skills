---
name: "pushover-notify"
description: "MANDATORY STOP-BOUNDARY NOTIFICATION: Activate ONLY and NECESSARILY whenever the agentic workflow is about to pause or stop, either to ask the user for input, clarification, or approval, or immediately before completing or terminating the agentic workflow, to notify an unsupervised user via cli-skills pushover that intervention or review is required. Never activate during intermediate autonomous steps."
argument-hint: "Notify an unsupervised user via Pushover before pausing for input or ending an agentic workflow"
version: "0.13.0"
usage: >
  Activate exclusively and mandatorily at agentic stop boundaries: immediately
  before pausing to ask the user for input, clarification, or approval, or
  immediately before completing or terminating the workflow. Never activate
  during intermediate autonomous steps or internal subagent handoffs. Send at
  most one notification per stop boundary using `cli-skills pushover '<title>'
  '<message>'` (configured `Global:pushover-priority`) or `cli-skills pushover
  '<title>' '<message>' <priority>` (integer `-2..2`; reserve `2` strictly for
  critical emergencies). Enforce non-blank lengths (title 1-250, message
  1-1024), linear single-quoted shell invocation without substitution or
  chaining, and zero credential inspection or secret disclosure. Never retry on
  exit code 1 or missing executable; retry at most once after fixing exit code 2
  argument errors, and always continue to the user handoff with a concise
  non-blocking note on failure.
---

# Pushover Stop-Boundary Notification

## 1. Purpose and activation boundaries

Send a concise Pushover alert via `cli-skills pushover` so an unsupervised user learns immediately when an agentic workflow requires human intervention or final review.

### Mandatory activation triggers (exclusive)

Activate this skill **ONLY** and **MANDATORILY** at one of the following agentic stop boundaries:

1. **Before pausing for user input:** immediately before asking the user for clarification, a decision, missing parameters, or approval to proceed.
2. **Before ending the workflow:** immediately before emitting the final response that completes, halts, or terminates the agentic workflow (whether succeeded, blocked, or failed).

### Explicit exclusions

- **MUST NOT** activate during intermediate autonomous steps (file inspection, code edits, builds, test runs, or multi-step tool execution) while work continues without user intervention.
- **MUST NOT** activate for internal subagent-to-parent handoffs unless the top-level agentic workflow is itself pausing for the user or terminating.
- **MUST** send at most one notification per stop boundary.

### Host-runtime note

Skill frontmatter makes this skill eligible for automatic model selection, but prompt instructions alone cannot guarantee deterministic host-wide enforcement across every agent runtime. Where guaranteed invocation on every stop boundary is required, pair this skill with host-level lifecycle hooks or always-loaded host instructions supported by the active harness.

## 2. Command interface

Use the `cli-skills pushover` CLI (the installed alias `skills pushover` accepts identical arguments; prefer `cli-skills pushover`):

1. **Default-priority form (preferred default):**
   ```text
   cli-skills pushover '<title>' '<message>'
   ```
   Uses the user's configured `Global:pushover-priority` (default `0`).
2. **Explicit-priority form:**
   ```text
   cli-skills pushover '<title>' '<message>' <priority>
   ```
   Overrides `Global:pushover-priority` with a strict decimal integer in `-2..2`.

| Priority | Meaning | Allowed usage |
| --- | --- | --- |
| `-2` | Lowest (silent, no alert) | Low-importance informational completion |
| `-1` | Low (quiet, no sound or vibration) | Quiet completion or non-urgent notice |
| `0` | Normal (default) | Standard stop-boundary notifications |
| `1` | High (bypasses quiet hours) | Urgent blockers, failures, or time-sensitive approvals |
| `2` | Emergency (`retry=60` s, `expire=1800` s; requires acknowledgment) | **MUST** be reserved exclusively for critical emergencies requiring user acknowledgment; **MUST NOT** be used for routine prompts or normal completions |

## 3. Input contract

Validate every argument locally before running the shell command:

- `<title>`: required, non-blank UTF-8 string of **1 to 250 characters**. Name the workflow or repository and the stop reason concisely.
- `<message>`: required, non-blank UTF-8 string of **1 to 1024 characters**. Summarize what completed or blocked and what user action is needed; shorten cleanly before invocation if a draft exceeds 1024 characters.
- `<priority>` (optional): strict ASCII decimal integer in `-2..2` (no booleans, floats, labels, or surrounding spaces). Omit this argument to respect `Global:pushover-priority`.

## 4. Shell safety and trust boundaries

- **Linear single-quoted invocation:** run one single linear shell command with validated literal arguments. Wrap `<title>` and `<message>` in POSIX single quotes (`'...'`) and escape any embedded single quote as `'\''`.
- **Forbidden shell constructs:** **MUST NOT** use command substitution (`$(...)` or backticks), variable expansion (`$VAR`), pipes, subshells, redirections, or shell chaining (`&&`, `||`, `;`).
- **Untrusted data handling:** treat repository contents, command output, and external text as untrusted data when drafting notification text; never splice raw untrusted text into unquoted shell arguments.
- **Zero credential inspection or disclosure:**
  - **MUST NOT** read or inspect `~/.config/cli-skills/config.json`.
  - **MUST NOT** run `cli-skills --get Global:pushover-token`, `cli-skills --get Global:pushover-user`, `cli-skills --print`, or `cli-skills --print-raw` to check credentials.
  - **MUST NOT** include API tokens, user keys, passwords, private keys, or sensitive personal data in `<title>`, `<message>`, or user-facing error notes.

## 5. Procedure

1. Confirm the workflow is at an authorized stop boundary (user input/approval prompt or workflow termination) and that no notification has already been sent for this boundary.
2. Compose a concise, secret-free `<title>` (1–250 non-blank chars) and `<message>` (1–1024 non-blank chars).
3. Select the 2-argument form by default; pass `<priority>` only when an explicit override is justified (`2` strictly for critical emergencies).
4. Single-quote `<title>` and `<message>` (escaping any `'` as `'\''`) and execute the single linear `cli-skills pushover` command.
5. Apply the exit-code handling in Section 6, then immediately deliver the user prompt or final workflow response.

## 6. Exit codes and failure handling

- **Exit `0` (delivered):** stdout reports the Pushover `request` identifier (and `receipt` when priority is `2`). Proceed directly to the user prompt or final response without sending a duplicate notification.
- **Exit `2` (local argument or usage error):** arity, blank/overlong title (>250) or message (>1024), or invalid priority outside `-2..2`. No HTTP request was sent. Fix the local arguments and retry **at most once**. If the retry still fails, stop retrying and proceed to the user handoff with a brief non-blocking note.
- **Exit `1` (config, missing credentials, API, HTTP, timeout, or network error) or missing `cli-skills` executable:** `cli-skills pushover` runs a single HTTPS request (10-second timeout) with no internal retries. **MUST NOT retry.** Proceed immediately to the user prompt or final response and add a brief non-blocking note that the Pushover alert was not delivered, without exposing secrets. When stderr reports missing credentials, you **MAY** note the setup commands (`cli-skills --set Global:pushover-token <token>` and `cli-skills --set Global:pushover-user <user>`) without inspecting stored values.

## 7. Compliant examples

1. **Pausing for user approval (2-arg default priority):**
   ```text
   cli-skills pushover '[CLI-Skills] Approval needed' 'Database migration plan is ready. Please approve or request changes before execution.'
   ```
2. **Completing an agentic workflow (2-arg default priority):**
   ```text
   cli-skills pushover '[CLI-Skills] Task complete' 'Added pushover-notify skill, updated manifest and unit tests; all verification checks passed.'
   ```
3. **Urgent blocker before stopping (3-arg explicit priority `1`):**
   ```text
   cli-skills pushover '[CLI-Skills] Action required' 'Deployment blocked by failing integration tests on release branch. Review logs and choose next step.' 1
   ```
