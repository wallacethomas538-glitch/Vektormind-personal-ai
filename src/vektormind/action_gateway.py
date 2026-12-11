"""Action Gateway (Phase 1 stub, from Oct 10, 2026 briefing).

Every state-changing action passes through here. Reasoning ability does
not grant execution ability. Low-risk actions run restricted; high-risk
actions need human approval. Nothing here executes anything yet.
"""

# action -> handling
POLICY = {
    "read_public_docs": "automatic",
    "summarize_local_docs": "automatic_within_scope",
    "read_private_data": "requires_data_permission",
    "send_message": "approval_required",
    "submit_external_form": "approval_required",
    "modify_production_data": "approval_required",
    "place_order": "approval_required",
    "deploy": "approval_required",
    "untrusted_shell_command": "block_or_explicit_review",
}


def handling(action: str) -> str:
    """Return the handling for an action. Unknown actions are blocked."""
    return POLICY.get(action, "block_or_explicit_review")


def needs_approval(action: str) -> bool:
    return handling(action) == "approval_required"


def preview(action: str, target: str, data: str = "") -> dict:
    """Show the exact operation, target, and material data before approval."""
    return {
        "action": action,
        "target": target,
        "data": data,
        "handling": handling(action),
        "approved": False,
    }


def check_destination(approved_recipient: str, actual_recipient: str) -> bool:
    """Destination binding: an approved message cannot be redirected."""
    return approved_recipient == actual_recipient


class AuditLog:
    """Durable audit record for every sensitive action (in-memory stub).

    Records: proposed action, authorization decision, execution result,
    and any error. Dry runs use mock services / isolated environments only.
    """

    def __init__(self):
        self.entries = []

    def record(self, action, decision, result=None, error=None):
        entry = {
            "action": action,
            "decision": decision,
            "result": result,
            "error": error,
        }
        self.entries.append(entry)
        return entry
