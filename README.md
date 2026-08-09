# prompt-engineering

A Claude Code plugin marketplace for subagent dispatch prompting.

## Plugins

### xml-prompting (0.4.0)

Structures Claude subagent (Task/Agent tool) dispatch prompts with XML
tags, per Anthropic's official prompting guidance. Ships:

- **Skill** `xml-prompting:xml-subagent-prompting` — when to use XML
  structure, a standard tag set, and dispatch templates for implementer,
  reviewer, and investigator subagents.
- **Hook** (PreToolUse) — denies dispatch prompts that embed data (code
  fence) or are 400+ chars with a multi-part shape (paragraphs plus a
  list) but contain no closed XML tag pair. Any closed tag pair counts,
  custom tags included; a long single instruction stays plain text. Fails
  open on errors. Requires `python3` on PATH.
- **Hook** (SessionStart) — injects the dispatch rule into every session
  so prompts are structured upfront instead of denied and retried, plus an
  advisory criterion for which work is worth a subagent at all. That
  criterion states only what the per-model prompting guides agree on: the
  clauses that invert between Opus 5 and Fable 5 are left out, because the
  injected text cannot know which model is running.

### codex-prompting (0.1.0)

Structures Codex MCP dispatches (`mcp__codex__codex`,
`mcp__codex__codex-reply`) — GPT-family Codex parses Markdown sections
best, so these dispatches use a Markdown recipe, not XML. Ships:

- **Skill** `codex-prompting:codex-subagent-prompting` — a five-section
  prompt recipe (Task / Context / Constraints / Verification / Expected
  output), agentic reminders, sandbox/approval-policy/cwd parameter
  mapping per task type (unattended MCP delegation stalls on
  `on-request`), threadId reuse for follow-ups, and templates for
  implementer, investigator, and reviewer dispatches.

No hook — guidance only.

## Install

```
/plugin marketplace add mookseong/subagent-prompt-engineering
/plugin install xml-prompting@prompt-engineering
/plugin install codex-prompting@prompt-engineering
```

For local development:

```
/plugin marketplace add /path/to/prompt-engineering
/plugin install xml-prompting@prompt-engineering
/plugin install codex-prompting@prompt-engineering
```

## Tests

```
python3 -m unittest tests.test_check_xml_prompt tests.test_templates
```

`test_templates` asserts every dispatch block under `references/` carries a
closed XML tag pair and is allowed by the hook — a template the plugin
would deny, or one that quietly lost its structure, is self-defeating.
