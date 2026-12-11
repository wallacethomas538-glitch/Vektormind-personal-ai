"""Security-review workflow (Day Four briefing, Oct 13, 2026).

Anthropic OSS Scanner is a free opt-in scan service for eligible
open-source projects, but its reports are model-generated WITHOUT human
review. This module defines the workflow that applies regardless of
which scanner produces a finding: no AI report authorizes a change by
itself. Human verification is a required stage.

Workflow: static analysis + dependency checks -> AI-assisted security
review -> human verification -> patch in isolated branch -> tests +
review -> approved merge.
"""

REVIEW_STAGES = (
    "static_analysis_and_dependency_checks",
    "ai_assisted_security_review",
    "human_verification",
    "patch_in_isolated_branch",
    "tests_and_review",
    "approved_merge",
)

# Priority areas from the briefing: what a review must cover first.
PRIORITY_AREAS = (
    "api_authentication_and_authorization",
    "secret_handling_and_log_redaction",
    "mcp_tool_permissions",
    "database_access_controls",
    "dependency_vulnerabilities",
    "unsafe_execution_of_agent_generated_commands",
)


def review_stages():
    """The security-review workflow stages, in order."""
    return list(REVIEW_STAGES)


def new_finding(summary, severity, reproducer=None, candidate_patch=None):
    """Record one security finding. A finding is a LEAD, not a verdict:
    it is unverified until a human reproduces it and confirms severity."""
    if severity not in ("low", "medium", "high", "critical"):
        raise ValueError("unknown severity: %r" % (severity,))
    return {
        "summary": summary,
        "severity": severity,
        "reproducer": reproducer,
        "candidate_patch": candidate_patch,
        "human_verified": False,
        "status": "unverified_lead",
    }


def verify_finding(finding, reproduced, confirmed_severity=None):
    """Human verification step. Returns a new record; the original is
    untouched. Only a reproduced finding may advance to patching."""
    verified = dict(finding)
    if not reproduced:
        verified["status"] = "rejected_not_reproduced"
        return verified
    verified["human_verified"] = True
    if confirmed_severity is not None:
        if confirmed_severity not in ("low", "medium", "high", "critical"):
            raise ValueError("unknown severity: %r" % (confirmed_severity,))
        verified["severity"] = confirmed_severity
    verified["status"] = "verified_ready_for_patch"
    return verified


def may_patch(finding):
    """A patch may only be prepared for a human-verified finding."""
    return finding.get("human_verified") is True and (
        finding.get("status") == "verified_ready_for_patch"
    )


# Anthropic OSS Scanner eligibility (verified Dec 11, 2026): established
# projects with critical impact on infrastructure/user security, judged
# case by case like OSS-Fuzz. Brand-new projects typically do NOT qualify.
def oss_scanner_eligibility(is_established, is_critical_infrastructure,
                            has_dependents):
    """Honest eligibility check. VektorMind is new, small, and not
    critical infrastructure, so it does not qualify — and this function
    must say so rather than assume enrollment is possible."""
    if is_established and is_critical_infrastructure and has_dependents:
        return {"eligible": "likely", "note": "Enroll by PR to anthropics/oss-scanner."}
    return {
        "eligible": "no",
        "note": "Does not meet OSS Scanner criteria (established + critical-impact + dependents). Use the review workflow above instead.",
    }


def vektormind_oss_scanner_eligibility():
    """VektorMind's own eligibility, stated plainly."""
    return oss_scanner_eligibility(
        is_established=False,
        is_critical_infrastructure=False,
        has_dependents=False,
    )
