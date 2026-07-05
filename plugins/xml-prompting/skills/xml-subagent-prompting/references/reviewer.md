# Reviewer Dispatch Template

Use when dispatching a subagent to review a diff, branch, or file. The
embedded diff is exactly the delimiter-collision case XML tags exist for.

## Skeleton

```text
<task>What to review and for what.</task>

<diff>
Verbatim diff. If reviewing a branch or files instead, replace with
<files> listing paths to read.
</diff>

<review_criteria>
- What to prioritize and what to flag
</review_criteria>

<output_format>
The exact finding format expected back.
</output_format>
```

## Example

```text
<task>Review the diff below for correctness, test coverage, and scope creep.</task>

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
- Correctness bugs first, style last
- Flag changes unrelated to the stated task
- Flag missing test cases for new branches
</review_criteria>

<output_format>
One line per finding: path:line — severity (critical/major/minor) —
problem — suggested fix. No praise. Empty list if clean.
</output_format>
```
