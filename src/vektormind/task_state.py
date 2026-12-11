"""Explicit task state + traceable tool-call records (Nov 1 briefing,
catch-up Oct 14-30; MCP 2026-07-28).

MCP is now stateless: no initialize handshake, no protocol sessions.
Long-running task state must live in the application database, never in
an MCP session. Every tool call is traceable: task id -> worker -> tool
-> why. Tool discovery uses cached, stable catalogs.
"""

TASK_STATUSES = ("created", "running", "waiting_approval", "completed", "failed")


def new_task(task_id, description, worker):
    """Create explicit task state. The task id, receipts, and approval
    status live here — not in any MCP session."""
    return {
        "task_id": task_id,
        "description": description,
        "worker": worker,
        "status": "created",
        "receipts": [],
        "approval_status": "not_requested",
    }


def set_status(task, status):
    """Move a task to a new status. Unknown statuses are refused."""
    if status not in TASK_STATUSES:
        raise ValueError("unknown task status: %r" % (status,))
    task["status"] = status
    return task


def add_receipt(task, receipt):
    """Attach an execution receipt to the task (what ran, what resulted)."""
    task["receipts"].append(receipt)
    return task


def request_approval(task):
    task["approval_status"] = "waiting"
    task["status"] = "waiting_approval"
    return task


def record_approval(task, approved):
    task["approval_status"] = "approved" if approved else "denied"
    if not approved:
        task["status"] = "failed"
    return task


class ToolCallTrace:
    """Traceable tool-call records: which worker invoked which tool,
    for which task, and why. Reconstruct any call after the fact."""

    def __init__(self):
        self.records = []

    def record(self, task_id, worker, tool, reason):
        entry = {
            "task_id": task_id,
            "worker": worker,
            "tool": tool,
            "reason": reason,
        }
        self.records.append(entry)
        return entry

    def for_task(self, task_id):
        return [r for r in self.records if r["task_id"] == task_id]


def tool_catalog(tools):
    """A cached, stable tool catalog for discovery: tool names only,
    in deterministic order. The catalog is a snapshot — re-discover
    when servers change, do not assume it stays current."""
    return sorted(set(tools))
