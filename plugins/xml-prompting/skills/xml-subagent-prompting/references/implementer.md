# Implementer Dispatch Template

Use when dispatching a subagent to write or modify code — plan tasks, bug
fixes, refactors. These dispatches always carry plan excerpts, target
files, constraints, and a report format, so they always get XML structure.

Write `<success_criteria>` as a command that can actually run, not a claim:
`./gradlew test --tests SignupTest`, not "tests pass". `<output_format>`
already demands the output verbatim, so the subagent returns evidence
rather than an assertion.

Do not add "verify your work", "double-check", or "use a subagent to
verify" to a dispatch. Current models already self-verify; these
instructions compound into over-verification and cost tokens without
improving results.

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
- Scope: implement exactly this task. No refactors, no extra abstractions,
  no features beyond what is asked.
</constraints>

<output_format>
Report: files changed, test command run, pass/fail output verbatim.
</output_format>

<success_criteria>
A command that can actually run, not a claim.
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
- Scope: implement exactly this task. No refactors, no extra abstractions,
  no features beyond what is asked.
</constraints>

<output_format>
Report: files changed, test command run, pass/fail output verbatim.
</output_format>

<success_criteria>
`npm test -- signup` passes. Invalid inputs rejected with field-level
errors.
</success_criteria>
```
