# Implementer Dispatch (Codex)

For code changes: features, fixes, refactors. Parameters:
`sandbox: workspace-write`, `approval-policy: on-failure`, `cwd: <repo root>`.

```markdown
# Task
In PartnerClassScheduleWaitlistServiceImpl, change cancelWaiting so it
skips waitlist rows whose member already has a confirmed booking for the
same schedule. Repository: /abs/path/to/repo.

## Context
cancelWaiting currently cancels every row for the schedule. Confirmed
bookings mean the member secured a seat; cancelling their waitlist row is
correct, but cancelling rows of members whose booking is for THIS schedule
loses their place when the booking is later refunded.

## Constraints
- Do not change the mapper interface signatures.
- Follow the existing service test style in src/test.

## Verification
./gradlew test — do not finish until it passes; fix failures it reveals.
Add a unit test covering the confirmed-booking case first, watch it fail,
then implement.

## Expected output
Report: files changed, commands run, test output verbatim, anything left
undone.

- Plan before editing; keep the plan short.
- Read the actual code before changing it; never guess file contents.
- Keep going until the task is fully done and verified, then stop.
```
