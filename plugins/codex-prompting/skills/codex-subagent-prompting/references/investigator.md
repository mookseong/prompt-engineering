# Investigator Dispatch (Codex)

For locating code, mapping usage, answering "where/what". Parameters:
`sandbox: read-only`, `approval-policy: never`, `cwd: <repo root>`.

```markdown
# Task
Find every reference (declaration, implementation, call site) of
cancelWaiting in /abs/path/to/repo.

## Constraints
- Search src/main only; never cite target/ or build/ output.
- Read-only investigation; do not propose fixes.

## Expected output
One line per reference: path:line — call|declaration|implementation.
No other prose.

- Read the actual code; never guess file contents or line numbers.
- Keep going until every reference is found, then stop.
```
