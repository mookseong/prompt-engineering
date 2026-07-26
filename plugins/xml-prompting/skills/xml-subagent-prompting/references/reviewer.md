# Reviewer Dispatch Template

Use when dispatching a subagent to review a diff, branch, or file. The
embedded diff is exactly the delimiter-collision case XML tags exist for.

Ask for coverage, not a filtered list. Current Claude models follow a
reporting cap literally: told to report only serious issues, they
investigate just as deeply and then withhold findings below the stated bar,
so recall drops while precision rises. Put what to examine in `<task>`, keep
`<review_criteria>` about how much to report, and filter the returned list
yourself before acting on it.

The `<review_criteria>` block below is fixed boilerplate — copy it as-is.
Customize `<task>` and `<output_format>` per review; leave the reporting
threshold alone.

## Skeleton

```text
<task>What to review, and what to examine it for.</task>

<diff>
Verbatim diff. If reviewing a branch or files instead, replace with
<files> listing paths to read.
</diff>

<review_criteria>
Report every issue you find, including ones you are uncertain about or
consider low-severity. Do not filter for importance or confidence at this
stage — the dispatching agent filters before acting. Your goal here is
coverage: better to surface a finding that gets filtered out than to
silently drop a real bug.
</review_criteria>

<output_format>
The exact finding format expected back. Include severity and confidence
fields so the caller can rank.
</output_format>
```

## Example

```text
<task>
Review the diff below. Examine it for correctness bugs, missing test cases
on new branches, and changes unrelated to the stated task.
</task>

<diff>
--- a/src/forms/signup.ts
+++ b/src/forms/signup.ts
@@ -1,3 +1,8 @@
+import { signupSchema } from "./signup.schema";
 function signup(input) {
+  const parsed = signupSchema.safeParse(input);
+  if (!parsed.success) return { errors: parsed.error.flatten().fieldErrors };
   return createUser(input)
 }
</diff>

<review_criteria>
Report every issue you find, including ones you are uncertain about or
consider low-severity. Do not filter for importance or confidence at this
stage — the dispatching agent filters before acting. Your goal here is
coverage: better to surface a finding that gets filtered out than to
silently drop a real bug.
</review_criteria>

<output_format>
One line per finding, fields in this order:
path:line, severity (critical/major/minor), confidence (high/med/low),
the problem, the suggested fix.
No praise. Empty list if clean.
</output_format>
```
