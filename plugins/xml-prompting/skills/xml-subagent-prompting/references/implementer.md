# Implementer Dispatch Template

Use when dispatching a subagent to write or modify code — plan tasks, bug
fixes, refactors. These dispatches always carry plan excerpts, target
files, constraints, and a report format, so they always get XML structure.

## Skeleton

```text
<task>One sentence: what to implement.</task>

<context>
Plan excerpt and prior decisions the subagent cannot discover on its own.
</context>

<files>
  <file path="...">target — what to change here</file>
  <file path="...">reference only — read for patterns, do not modify</file>
</files>

<constraints>
- TDD: write the failing test first
- Files that must not be modified
- Style rules to follow
</constraints>

<output_format>
Report: files changed, test command run, pass/fail output verbatim.
</output_format>

<success_criteria>
Concrete, checkable completion conditions.
</success_criteria>
```

## Example

```text
<task>Implement task 3 from the plan: add input validation to the signup form.</task>

<context>
Plan excerpt: task 3 requires rejecting invalid signup input with
field-level errors. Prior decision: zod is the chosen validation library.
</context>

<files>
  <file path="src/forms/signup.ts">target — add validation here</file>
  <file path="src/schemas/user.ts">reference only — follow its zod patterns</file>
</files>

<constraints>
- TDD: write the failing test first
- Do not modify src/schemas/user.ts
- Match existing code style
</constraints>

<output_format>
Report: files changed, test command run, pass/fail output verbatim.
</output_format>

<success_criteria>
All new and existing tests pass. Invalid inputs rejected with
field-level errors.
</success_criteria>
```
