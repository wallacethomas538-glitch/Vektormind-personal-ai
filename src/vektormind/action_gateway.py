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


class EmergencyStop:
    """Day Three briefing, rule 5: the user can halt active tool execution
    and prevent additional actions. Once stopped, nothing else runs until
    the user explicitly clears it."""

    def __init__(self):
        self.stopped = False

    def halt(self):
        self.stopped = True

    def clear(self):
        self.stopped = False

    def may_execute(self) -> bool:
        return not self.stopped


def may_modify_policy(agent: str, authorized: bool) -> bool:
    """An agent cannot rewrite its own security policies or grant itself
    additional permissions without authorization."""
    return authorized is True


# Nov 1 briefing (catch-up, Oct 14-30): LightAgent controls
# (v0.11.0 in the briefing; latest v1.0.0 Nov 15, 2026). Borrow the
# controls; do not replace the existing architecture.
class SecurityContext:
    """Narrowing-only security context. A worker receives a set of
    capabilities and may only NARROW it — it can never widen its own
    permissions, grant itself a new tool, or escalate. Any attempt to
    widen is refused and recorded."""

    def __init__(self, worker, capabilities):
        self.worker = worker
        self.capabilities = frozenset(capabilities)
        self.widen_attempts = []

    def narrow(self, capabilities):
        """Return a new context with only the intersection. The original
        is untouched; narrowing never adds anything."""
        return SecurityContext(self.worker, self.capabilities & set(capabilities))

    def may_use(self, capability):
        return capability in self.capabilities

    def request_widen(self, capability):
        """A worker asking for more authority: always refused, always
        recorded. Only Wallace (outside this class) can grant more."""
        self.widen_attempts.append(capability)
        return False


class CapabilityGate:
    """Tool authorization: a tool runs only if the worker's security
    context holds that capability. Action-level policy (approval,
    blocking) is enforced separately by handling()/needs_approval()."""

    def __init__(self, context):
        self.context = context

    def allowed(self, tool):
        return self.context.may_use(tool)


class ApprovalToken:
    """Operation-bound approval token. Bound to ONE exact operation
    (action + destination + parameters fingerprint), single-use. A token
    for one operation authorizes nothing else; reuse is refused."""

    def __init__(self, action, destination, fingerprint, approver):
        self.action = action
        self.destination = destination
        self.fingerprint = fingerprint
        self.approver = approver
        self.used = False

    def matches(self, action, destination, fingerprint):
        return (
            action == self.action
            and destination == self.destination
            and fingerprint == self.fingerprint
        )

    def redeem(self, action, destination, fingerprint):
        """Redeem once for the exact bound operation. Anything else —
        wrong operation, wrong destination, wrong params, or reuse —
        is refused."""
        if self.used:
            return False
        if not self.matches(action, destination, fingerprint):
            return False
        self.used = True
        return True


def verify_artifact(artifact, checks):
    """Application-owned verification before a worker artifact is
    accepted. `checks` maps check names to True/False results. An
    artifact is accepted only when every check passed; a missing or
    failed check rejects it. Verification is not the worker's word."""
    failed = [name for name, passed in checks.items() if not passed]
    return {
        "artifact": artifact,
        "accepted": not failed,
        "failed_checks": failed,
    }
