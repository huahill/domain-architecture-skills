# Presentation architecture

Use this for a business-facing view on any platform. A simple read-only client and a server-rendered form both qualify. A visual-only change follows the project's design system. Keep technology, type names, styles and file layout local.

## Trace one user decision

1. Name the user, task, visible resource and question the view must answer. Compare every entry point, including read-only access and history. Respect the information each user may see.
2. Identify the owner and evidence for each fact, command permission and rejection. Separate a resource's condition from progress of an operation on it. An execution engine's internal states can have several business meanings.
3. Specify the visible outcome, available action, local interaction and fallback independently. Do not infer business progress from a button, permission, URL, elapsed time, ordering, message delivery or successful submission. Ask the application owner for a missing fact when necessary. Prefer a truthful coarser statement to guessing.
4. Render simple facts directly. Extract a presentation model when translating combinations, sharing behavior across views, or independently testing meaningful decisions. Let the enclosing interaction coordinate reads, submissions and refresh. Views render and emit intent. These responsibilities can share a component. Avoid a second business state machine and global state solely for formatting.
5. Choose language and detail by what users can decide. Merge equivalent outcomes in a summary. Distinguish automatic waiting from input required. Preserve uncertainty and actionable exceptions. Keep labels understandable without color. Never expose internal codes as a fallback.
6. Derive action visibility, eligibility and target from the application decision. Recheck at command execution. Never grant an action from a label. Local confirmation, pending submission and duplicate-click protection do not change business facts. A read-only user can see the same permitted facts with different actions.

## Feedback and time

- Count stable planned units only when their meaning and total are reliable. Account for retries, nested details and skipped work. Displaying completed steps does not estimate elapsed time or establish overall completion.
- Use one primary feedback location per outcome. When an updated view already confirms success, omit a duplicate notification. When an effect is invisible, acknowledge it briefly. Keep actionable errors near their cause. Offer recovery only when allowed.
- Distinguish loading, unknown state, rejected commands, lost responses and failed refresh. Preserve last known facts only for the same scope and mark stale data. Ignore late responses. Prevent writes that need uncertain facts. Reconcile an ambiguous submission before repeating it.
- Keep sensitive details within the permitted audience. Do not infer current actions from a historical snapshot.

## Command intent and replay

- Fix the command intent (idempotency) key at the interaction boundary before the user confirms or triggers submission, and keep that same key across retries or fault replays of the same intent. Rotate the key only after the command reaches a terminal outcome or the user explicitly starts a new action.
- Pass the fixed intent key unchanged through to the application layer. Never generate a fresh UUID inside the submit callback or retry handler; minting a key at submit time defeats deduplication and turns a fault replay into a second command.
- Do not rely on UI-only guards (such as disabling buttons, local pending flags, or transport sequence numbers) to prevent duplicate execution across lost responses or session failover; authoritative idempotency belongs to the application layer.
- Distinguish commands whose effects commit in a local transaction (safe to replay with the same intent key) from commands that invoke external remote side effects. When an external call returns an ambiguous or unknown outcome (`OUTCOME_UNKNOWN`), forbid automatic replay; show the uncertain outcome truthfully and require reconciliation or user verification before issuing a new command.

## Verify with examples

| Scenario | Facts | Expected display | Permitted action | Counterexample to reject |
|---|---|---|---|---|
| Example A, read-only list | A reviewer and a read-only observer can see a pending request | Both see waiting for review | Only the reviewer may approve | Observer sees completed because the button is absent |
| Example B, server-rendered form | Save succeeded and the returned page includes the new address | Updated address | Edit if permitted | A duplicate success banner obscures a later refresh error |
| Example C, retried command | A submit response is lost after a remote side-effect call leaves the outcome unknown | Outcome unknown; verification required | Reconcile or inspect current state | The submit handler generates a new UUID and automatically replays the remote call |

For each affected entry point, record the source of facts, expected display, enabled actions and a test that would fail for a plausible wrong result. Vary permissions with facts held constant, then vary facts with permissions held constant. Exercise submission, lost response, refresh, failure and history where applicable. Include a rendered interaction check alongside any mapping tests. Use the local test framework.

These are responsibility boundaries. Presentation Model and Separated Presentation are useful design references. No named pattern, platform, library, separate deployment or folder is required.
