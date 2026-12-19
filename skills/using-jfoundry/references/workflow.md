# Workflow engine adoption

Read the selected release's workflow guide. Verify the runtime, persistence adapter and database
product together. Check migration, row locking and pagination support. Verify the transaction
connection is shared with local business writes and prove joint rollback. Resolve actual coordinates, properties, schemas and APIs from that release.
Preserve the architecture handoff's business boundary. Translate a frozen plan in an adapter and
register handlers using stable identifiers. Keep inputs and shared outputs explicitly encoded.
Confirm old persisted identifiers can still be read during the transition.

Use a shared local transaction only for work that can commit with settlement on the same resource.
Keep external work outside that transaction. Check current execution authority at the point of effect.
A lost lease or checkpoint alone cannot settle an unknown outcome. Reconcile against durable target
evidence before replay. Use reliable messaging when delivery must survive commit and process loss.
It does not prove an arbitrary remote effect happened once.

Test rollback, delayed or duplicate signals, stale execution, recovery with committed work and an
engine substitute through the business port. Exercise the selected deployment mode. Use a native
executable to substantiate a native compatibility claim.
