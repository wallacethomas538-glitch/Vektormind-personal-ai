"""Hermes stability health check (Roadmap step 1, Phase 1).

Confirm the installed version, provider configuration, and health checks.
Review release notes against the installed version. Do NOT run an update
merely because a release exists. This module only REPORTS what it is told
or can read locally; it updates nothing and touches no live install.
"""

CURRENT_REFERENCE_VERSION = "1.0.2"  # Hermes Agent, Dec 11, 2026


def check(installed_version=None, providers_configured=()):
    """Return a health report. Unknown version stays UNKNOWN, never guessed."""
    version = installed_version or "UNKNOWN"
    return {
        "installed_version": version,
        "reference_version": CURRENT_REFERENCE_VERSION,
        "version_matches_reference": version == CURRENT_REFERENCE_VERSION,
        "providers_configured": sorted(providers_configured),
        "status": "OK" if version != "UNKNOWN" else "UNKNOWN",
        "note": "Compare release notes with the installed version before any update.",
    }
