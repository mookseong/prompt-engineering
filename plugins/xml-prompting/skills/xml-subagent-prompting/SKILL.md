---
name: xml-subagent-prompting
description: Use when dispatching subagents (Task/Agent tool) with prompts
  that mix multiple parts (task + context, constraints, output format) or
  embed data (code, diffs, plan excerpts, error logs). Structures dispatch
  prompts with XML tags so the subagent parses them unambiguously. Skip for
  short single-instruction dispatches with no embedded data.
---

# XML Subagent Prompting

Structure subagent dispatch prompts with XML tags, per Anthropic's official
prompting guidance: "XML tags help Claude parse complex prompts
unambiguously, especially when your prompt mixes instructions, context,
examples, and variable inputs."

Codex MCP dispatches (mcp__codex__codex) are NOT covered here — use
codex-prompting:codex-subagent-prompting (Markdown sections) instead.

A companion PreToolUse hook enforces this: a dispatch prompt that contains
a code fence, or is 400+ characters with a multi-part shape (several
paragraphs plus a bullet or numbered list), but has no closed XML tag pair,
is denied. Any properly closed tag pair counts as structure (custom tags
like `<scope>` or `<diff>` included), not just the standard tags below. A
long single instruction with no parts stays plain text. If a dispatch gets
denied, restructure it using this skill and retry. A SessionStart hook also
injects this rule into every session so dispatches are structured upfront.

## When to apply

Use XML structure when ANY of these hold:

1. **Multiple part types** — the prompt combines an instruction with two or
   more of: context, constraints, examples, output format.
2. **Embedded data** — the prompt contains code, a diff, file contents, a
   plan excerpt, or an error log. This is the key case: XML tags prevent
   the embedded markdown or code from colliding with your own formatting.
3. **Specified output format** — you are telling the subagent what shape to
   return.

If none apply (a one-or-two-sentence instruction with no embedded data),
send plain text. Prompt length alone is deliberately NOT a criterion: a
long single instruction is fine as plain text, and a short prompt with an
embedded diff still needs tags.

Modern Claude models parse structure without XML; headings and whitespace
often suffice. The trigger cases above — mixed content types, hard content
boundaries — are the ones Anthropic's guidance still names as XML's
remaining edge.

## Standard tags

| Tag | Purpose |
|---|---|
| `<task>` | What to do. Always first. |
| `<context>` | Background: plan excerpts, prior decisions, architecture notes. |
| `<files>` | Target file paths. Nest `<file path="...">` entries. |
| `<constraints>` | Rules: files not to touch, TDD required, style rules. |
| `<data>` | Verbatim code/diff/log. Rename by content: `<diff>`, `<error_log>`, `<code>`. |
| `<output_format>` | The shape the subagent's reply must take. |
| `<success_criteria>` | Concrete, checkable completion conditions. |

## Rules

1. **Consistent tag names.** Same meaning, same tag, every dispatch.
2. **Nest for hierarchy.** Multiple files go inside `<files>`; multiple
   documents inside `<documents>` with one `<document>` each.
3. **Tags do not replace prose.** Inside `<task>` write clear, complete
   sentences. Tags structure content; they are not the content.
4. **Keep data verbatim.** Paste code/diffs/logs unmodified inside their
   tag. If the data itself contains the same tag literal, rename the outer
   tag (e.g. `<patch_content>` instead of `<diff>`).
5. **Write dispatches in English.** Dispatch prompts are
   machine-to-machine; English keeps them consistent with the identifiers,
   paths, and tool output they carry, and costs fewer tokens in the
   caller's context. Exceptions: verbatim data stays verbatim (rule 4), and
   domain nouns keep whatever language the project's own specs use.

## Example

Before — parts and data blur together:

```text
Implement task 3 from the plan: add input validation to the signup form.
The plan says to use zod, patterns are in src/schemas/user.ts but don't
modify that file. Write a failing test first. Current code:
function signup(input) { return createUser(input) }
Report back which files you changed and the test output.
```

After — every part unambiguous:

```text
<task>Implement task 3 from the plan: add input validation to the signup form.</task>

<context>
Plan excerpt: task 3 requires field-level validation errors on the signup form.
Prior decision: zod is the chosen validation library.
</context>

<files>
  <file path="src/forms/signup.ts">target — add validation here</file>
  <file path="src/schemas/user.ts">reference only — follow its zod patterns</file>
</files>

<constraints>
- TDD: write the failing test first
- Do not modify src/schemas/user.ts
</constraints>

<code>
function signup(input) { return createUser(input) }
</code>

<output_format>
Report: files changed, test command run, pass/fail output verbatim.
</output_format>
```

## Templates

Read the matching template before composing the dispatch prompt:

| Dispatch type | Template |
|---|---|
| Implementing/modifying code from a plan or task | `references/implementer.md` |
| Reviewing a diff, branch, or file | `references/reviewer.md` |
| Locating code, mapping usage, answering "where/what" | `references/investigator.md` |

The reviewer template asks for coverage, not a filtered list. Filter before
acting on findings — that is the caller's job, not the subagent's.
