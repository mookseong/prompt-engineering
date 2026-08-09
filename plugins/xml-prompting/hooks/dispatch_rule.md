XML DISPATCH RULE (xml-prompting plugin, enforced by PreToolUse hook):

Every Agent/Task dispatch prompt that embeds data (code fence, diff, log,
file contents) OR is 400+ characters with multiple parts (task + context,
constraints, lists, output format) MUST be structured with XML tags:
<task> (always first), plus <context>, <constraints>, <output_format> as
needed (also <scope>, <files>, <data>). A long single instruction with no
parts and no embedded data stays plain text.

This applies to dispatches composed by ANY skill or workflow — including
superpowers (subagent-driven-development, dispatching-parallel-agents,
requesting-code-review, etc.). When such a skill says "dispatch a subagent
with this prompt", restructure that prompt into XML tags BEFORE calling the
Agent tool. Non-compliant dispatches are denied by a hook — structure them
upfront instead of retrying after denial.

WHEN TO DISPATCH (advisory, not hook-enforced): delegate work that is
genuinely independent and large enough to earn its own context — a wide
investigation, a parallelizable subtask — and not work you can finish in a
handful of tool calls.

Templates: xml-prompting:xml-subagent-prompting skill, references/
(implementer.md, reviewer.md, investigator.md).
