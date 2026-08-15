"""Tests for the F0 rules engine.

Every fixture here is synthetic (N-002). No real CV, no real job advert.
"""

import pytest
from pydantic import ValidationError

from shouldiapply.engine import assess
from shouldiapply.models import (
    CandidateProfile,
    JobPosting,
    Requirement,
    RequirementKind,
    Skill,
    Verdict,
    VerdictStatus,
)


@pytest.fixture
def posting() -> JobPosting:
    return JobPosting(
        posting_id="P-001",
        title="Administrativo/a de RRHH",
        requirements=(
            Requirement(
                requirement_id="R-001",
                skill="Excel avanzado",
                kind=RequirementKind.MANDATORY,
                source_text="Imprescindible dominio de Excel avanzado.",
            ),
            Requirement(
                requirement_id="R-002",
                skill="Nóminas",
                kind=RequirementKind.MANDATORY,
                source_text="Requisito mínimo: gestión de nóminas.",
            ),
            Requirement(
                requirement_id="R-003",
                skill="Inglés B2",
                kind=RequirementKind.DESIRABLE,
                source_text="Se valorará nivel de inglés B2.",
            ),
        ),
    )


@pytest.fixture
def profile() -> CandidateProfile:
    return CandidateProfile(
        profile_id="C-001",
        skills=(
            Skill(skill="excel avanzado", source_text="Excel avanzado: tablas dinámicas."),
            Skill(skill="Inglés B2", source_text="Inglés B2 acreditado en 2024."),
        ),
    )


def test_matching_skill_is_met(posting: JobPosting, profile: CandidateProfile) -> None:
    result = assess(posting, profile)
    verdict = result.verdicts[0]
    assert verdict.requirement_id == "R-001"
    assert verdict.status is VerdictStatus.MET
    assert verdict.profile_evidence == "Excel avanzado: tablas dinámicas."


def test_absent_skill_is_not_stated_not_unmet(
    posting: JobPosting, profile: CandidateProfile
) -> None:
    """Silence in the profile is NOT_STATED. The distinction is the point (D-006)."""
    result = assess(posting, profile)
    verdict = result.verdicts[1]
    assert verdict.status is VerdictStatus.NOT_STATED
    assert verdict.profile_evidence is None


def test_every_verdict_cites_the_posting(
    posting: JobPosting, profile: CandidateProfile
) -> None:
    result = assess(posting, profile)
    assert all(v.posting_evidence for v in result.verdicts)


def test_normalization_ignores_case_and_spacing() -> None:
    """'Excel avanzado' in the posting matches 'excel  AVANZADO' in the profile."""
    posting = JobPosting(
        posting_id="P-002",
        title="Prueba",
        requirements=(
            Requirement(
                requirement_id="R-001",
                skill="  Excel   AVANZADO ",
                kind=RequirementKind.MANDATORY,
                source_text="Excel avanzado.",
            ),
        ),
    )
    profile = CandidateProfile(
        profile_id="C-002",
        skills=(Skill(skill="excel avanzado", source_text="Excel avanzado."),),
    )
    assert assess(posting, profile).verdicts[0].status is VerdictStatus.MET


def test_mandatory_summary_is_a_ratio_never_a_percentage(
    posting: JobPosting, profile: CandidateProfile
) -> None:
    assert assess(posting, profile).mandatory_summary == "1 de 2 excluyentes"


def test_desirable_never_counts_as_mandatory(
    posting: JobPosting, profile: CandidateProfile
) -> None:
    result = assess(posting, profile)
    assert result.count(VerdictStatus.MET, RequirementKind.MANDATORY) == 1
    assert result.count(VerdictStatus.MET, RequirementKind.DESIRABLE) == 1


def test_met_verdict_without_profile_evidence_is_rejected() -> None:
    """D-006: no citation, no verdict. The model refuses to be built."""
    with pytest.raises(ValidationError):
        Verdict(
            requirement_id="R-001",
            kind=RequirementKind.MANDATORY,
            status=VerdictStatus.MET,
            posting_evidence="Excel avanzado.",
        )


def test_empty_posting_yields_empty_assessment(profile: CandidateProfile) -> None:
    empty = JobPosting(posting_id="P-003", title="Sin requisitos")
    assert assess(empty, profile).verdicts == ()
