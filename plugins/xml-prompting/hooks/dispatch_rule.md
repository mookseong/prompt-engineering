XML DISPATCH RULE (xml-prompting plugin, enforced by PreToolUse hook):

Every Agent/Task dispatch prompt that is 400+ characters OR embeds data
(code fence, diff, log, file contents) MUST be structured with XML tags:
<task> (always first), plus <context>, <constraints>, <output_format> as
needed (also <scope>, <files>, <data>).

This applies to dispatches composed by ANY skill or workflow — including
superpowers (subagent-driven-development, dispatching-parallel-agents,
requesting-code-review, etc.). When such a skill says "dispatch a subagent
with this prompt", restructure that prompt into XML tags BEFORE calling the
Agent tool. Non-compliant dispatches are denied by a hook — structure them
upfront instead of retrying after denial.

Templates: xml-prompting:xml-subagent-prompting skill, references/
(implementer.md, reviewer.md, investigator.md).
