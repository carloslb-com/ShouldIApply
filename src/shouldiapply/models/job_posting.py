"""Job posting model: the employer's text once extracted and structured.

The distinction between mandatory and desirable requirements is first class
here, not an optional flag bolted on later. See BITACORA N-005: Spanish job
adverts mix "imprescindible", "requisitos mínimos", "se valorará" and
"deseable", and any result that ignores the difference is noise.
"""

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, field_validator

from shouldiapply.normalization import normalize


class RequirementKind(StrEnum):
    """Whether failing a requirement disqualifies the candidate.

    Attributes:
        MANDATORY: Excluding requirement. Not meeting it rules the candidate out.
        DESIRABLE: Merit that adds value but never disqualifies.
    """

    MANDATORY = "mandatory"
    DESIRABLE = "desirable"


class Requirement(BaseModel):
    """A single requirement extracted from a job posting.

    Attributes:
        requirement_id: Stable identifier, unique within the posting.
        skill: Normalized token the rules engine compares against.
        kind: Whether the requirement is excluding or merely desirable.
        source_text: The literal line of the posting this was taken from.
            D-006 forbids emitting a verdict without quoting its evidence,
            so this is required, not optional.
    """

    model_config = ConfigDict(frozen=True)

    requirement_id: str = Field(min_length=1)
    skill: str = Field(min_length=1)
    kind: RequirementKind
    source_text: str = Field(min_length=1)

    @field_validator("skill")
    @classmethod
    def _normalize_skill(cls, value: str) -> str:
        """Normalize the skill token at validation time."""
        return normalize(value)


class JobPosting(BaseModel):
    """A structured job posting.

    Attributes:
        posting_id: Stable identifier for this posting.
        title: Job title as published.
        requirements: Every requirement extracted from the posting.
    """

    model_config = ConfigDict(frozen=True)

    posting_id: str = Field(min_length=1)
    title: str = Field(min_length=1)
    requirements: tuple[Requirement, ...] = ()

    @property
    def mandatory_requirements(self) -> tuple[Requirement, ...]:
        """Return only the excluding requirements.

        Returns:
            The requirements whose kind is ``MANDATORY``.
        """
        return tuple(r for r in self.requirements if r.kind is RequirementKind.MANDATORY)

    @property
    def desirable_requirements(self) -> tuple[Requirement, ...]:
        """Return only the merit-scoring requirements.

        Returns:
            The requirements whose kind is ``DESIRABLE``.
        """
        return tuple(r for r in self.requirements if r.kind is RequirementKind.DESIRABLE)
