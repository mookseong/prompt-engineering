---
name: codex-subagent-prompting
description: Use when delegating coding, investigation, or review to Codex
  via the codex MCP tools (mcp__codex__codex, mcp__codex__codex-reply),
  before composing the prompt or choosing sandbox/approval-policy/cwd
  parameters. Also use when sending follow-up feedback to an existing Codex
  session. Not for Claude subagent (Task/Agent tool) dispatches — use
  xml-prompting:xml-subagent-prompting there.
---

# Codex Subagent Prompting

Codex is a GPT-family agent: it parses Markdown-sectioned prompts best and
follows instructions literally — what you don't spell out, it won't infer.
Claude subagent dispatches use XML tags; Codex dispatches use the Markdown
recipe below. Do not mix the two styles.

## Prompt recipe

Every delegation prompt is these sections, in this order:

```markdown
# Task
One paragraph: what to change/find and where (absolute repo path).

## Context
Only what Codex cannot discover from the repo itself: domain meaning,
prior decisions, why the current behavior is wrong.

## Constraints
- Files or areas not to touch
- Style/idiom rules that matter for this change

## Verification
Exact commands (e.g. `./gradlew test`). State: do not finish until they
pass; fix failures they reveal.

## Expected output
Report: files changed, commands run, test output verbatim, anything left
undone.
```

End the prompt with these three reminders (GPT agentic staples — Codex
under-plans and stops early without them):

```markdown
- Plan before editing; keep the plan short.
- Read the actual code before changing it; never guess file contents.
- Keep going until the task is fully done and verified, then stop.
```

## Tool parameters

| Task type | sandbox | approval-policy |
|---|---|---|
| investigate / review | `read-only` | `never` |
| implement / fix / refactor | `workspace-write` | `on-failure` |

- MCP delegation is unattended: `on-request` and `untrusted` stall forever
  waiting for an approval nobody will give. Never use them for dispatch.
- `danger-full-access`: only when the user explicitly asked for it.
- `cwd`: always set, absolute repo root. Relative paths resolve against the
  server process, not your session.
- `model`: omit unless the user asked for a specific one.
- `developer-instructions`: standing house rules only (commit style, test
  framework conventions) — never task content; task content goes in prompt.

## Follow-ups

Iterating on the same task (review feedback, test failures, scope
additions): call `mcp__codex__codex-reply` with the `threadId` from the
first call. A fresh `mcp__codex__codex` session starts with zero memory of
the previous work.

## Templates

Read the matching template before composing:
`references/implementer.md`, `references/investigator.md`,
`references/reviewer.md`.
