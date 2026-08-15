"""Deterministic rules engine: ``(JobPosting, CandidateProfile) -> Assessment``.

This module is the heart of the project and it knows nothing about LLMs, PDFs
or OCR (D-001). Given the same inputs it always returns the same output, which
is what makes the verdict auditable and testable (D-002).

Phase F0 ships a single rule: exact skill match. Rules grow one at a time, and
a field only enters the models when a rule needs it (D-017).
"""

from shouldiapply.models.assessment import Assessment, Verdict, VerdictStatus
from shouldiapply.models.candidate_profile import CandidateProfile
from shouldiapply.models.job_posting import JobPosting, Requirement


def _assess_exact_match(requirement: Requirement, profile: CandidateProfile) -> Verdict:
    """Resolve one requirement by exact skill match.

    The only rule implemented in F0. A missing skill yields ``NOT_STATED``
    rather than ``UNMET``: silence in the profile is not the same as a
    negative claim, and only the first is fixable by editing the CV (D-006).

    Args:
        requirement: The requirement to resolve.
        profile: The candidate profile to resolve it against.

    Returns:
        The verdict, carrying evidence from both sides.
    """
    match = profile.find_skill(requirement.skill)
    if match is None:
        return Verdict(
            requirement_id=requirement.requirement_id,
            kind=requirement.kind,
            status=VerdictStatus.NOT_STATED,
            posting_evidence=requirement.source_text,
        )
    return Verdict(
        requirement_id=requirement.requirement_id,
        kind=requirement.kind,
        status=VerdictStatus.MET,
        posting_evidence=requirement.source_text,
        profile_evidence=match.source_text,
    )


def assess(posting: JobPosting, profile: CandidateProfile) -> Assessment:
    """Compare a profile against a posting and return the verdict set.

    Args:
        posting: The structured job posting.
        profile: The structured candidate profile.

    Returns:
        One verdict per requirement, in the order the posting declares them.
    """
    verdicts = tuple(_assess_exact_match(r, profile) for r in posting.requirements)
    return Assessment(
        posting_id=posting.posting_id,
        profile_id=profile.profile_id,
        verdicts=verdicts,
    )
