"""Pydantic data models shared by every layer of the application."""

from shouldiapply.models.assessment import Assessment, Verdict, VerdictStatus
from shouldiapply.models.candidate_profile import CandidateProfile, Skill
from shouldiapply.models.job_posting import JobPosting, Requirement, RequirementKind

__all__ = [
    "Assessment",
    "CandidateProfile",
    "JobPosting",
    "Requirement",
    "RequirementKind",
    "Skill",
    "Verdict",
    "VerdictStatus",
]
