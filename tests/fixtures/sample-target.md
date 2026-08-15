# Target Contract: sample / v1

## Outcome

A signed-in user can export their own workspace data as JSON without gaining access to another workspace.

## Acceptance matrix

| ID | Given | When | Then / threshold | Evidence source | Required |
| --- | --- | --- | --- | --- | --- |
| AC1 | signed-in owner | requests export | valid JSON includes required records | contract and scenario test | yes |
| AC2 | user from another workspace | requests export | request is rejected with no data disclosure | negative authorization test | yes |

## Non-goals

- Scheduled exports
- CSV output
- Cross-workspace administration
