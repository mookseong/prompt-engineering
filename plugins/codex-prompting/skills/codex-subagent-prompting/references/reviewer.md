# Reviewer Dispatch (Codex)

For reviewing a diff, branch, or file. Parameters: `sandbox: read-only`,
`approval-policy: never`, `cwd: <repo root>`.

```markdown
# Task
Review the working-tree diff of /abs/path/to/repo (git diff) for
correctness bugs only.

## Constraints
- Read-only; do not fix anything.
- Skip style/formatting nits unless they change behavior.

## Expected output
One line per finding: path:line — severity — problem — suggested fix.
If no findings, say exactly: no findings.

- Read the surrounding code before judging a hunk; never guess context.
- Keep going until the whole diff is reviewed, then stop.
```

Follow-up (author responds to a finding): use `mcp__codex__codex-reply`
with the original `threadId`, not a new session.
