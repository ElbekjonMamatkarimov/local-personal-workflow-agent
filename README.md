# Local Personal Workflow Agent

A safe, local-first workflow assistant prototype that filters and summarizes events from email, messenger, and app connectors without sending messages or changing accounts.

## Safety model

- Input is local JSON representing a connector event.
- Summaries and labels are prepared in dry-run mode.
- Sending, deleting, archiving, and settings changes are always marked `approval_required`.
- Unknown actions are blocked.
- The output includes an audit record showing that no external action occurred.

The repository uses mock connector events by design. A production integration would need explicit per-connector permissions, encrypted local storage, revocation, audit logs, and a user confirmation screen before any external write.

## Run

```bash
python3 local_personal_workflow_agent.py sample_workflow_event.json
python3 local_personal_workflow_agent.py sample_workflow_event.json --output result.json
```

Standard library only. MIT licensed.
