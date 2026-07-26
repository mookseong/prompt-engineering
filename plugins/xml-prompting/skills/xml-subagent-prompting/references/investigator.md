# Investigator Dispatch Template

Use when dispatching a subagent to locate code, map usage, or answer
"where/what" questions — but only when you specify a search scope or a
return format. A bare one-sentence question stays plain text.

## Skeleton

```text
<task>The question to answer.</task>

<scope>
Directories to search, plus legacy or alternative naming to check.
</scope>

<constraints>
- Read the files before answering; never report a path or line you have not
  opened.
- Stay inside the stated scope. If the answer needs a wider search, report
  what you found and where you stopped instead of expanding.
</constraints>

<output_format>
The exact return shape: usually a file:line table.
</output_format>
```

## Example

```text
<task>Find every place user session tokens are read or written.</task>

<scope>
src/auth/, src/middleware/ — also check legacy naming: "sessionKey", "authToken".
</scope>

<constraints>
- Read the files before answering; never report a path or line you have not
  opened.
- Stay inside the stated scope. If the answer needs a wider search, report
  what you found and where you stopped instead of expanding.
</constraints>

<output_format>
Table: file:line — read|write — one-line context. No fix suggestions.
</output_format>
```
