"""Candidate profile model: the person's own structured data.

This is what the user writes about themselves, by hand in phase F1 and from
their CV later on. It never leaves the machine (D-010).
"""

from pydantic import BaseModel, ConfigDict, Field, field_validator

from shouldiapply.normalization import normalize


class Skill(BaseModel):
    """A single capability claimed in the candidate profile.

    Attributes:
        skill: Normalized token the rules engine compares against.
        source_text: The literal line of the profile backing this claim.
            Required for the same reason as in ``Requirement``: D-006 needs
            evidence on both sides of every verdict.
    """

    model_config = ConfigDict(frozen=True)

    skill: str = Field(min_length=1)
    source_text: str = Field(min_length=1)

    @field_validator("skill")
    @classmethod
    def _normalize_skill(cls, value: str) -> str:
        """Normalize the skill token at validation time."""
        return normalize(value)


class CandidateProfile(BaseModel):
    """A structured candidate profile.

    Attributes:
        profile_id: Stable identifier for this profile.
        skills: Every capability the candidate claims.
    """

    model_config = ConfigDict(frozen=True)

    profile_id: str = Field(min_length=1)
    skills: tuple[Skill, ...] = ()

    def find_skill(self, token: str) -> Skill | None:
        """Look up a skill by its normalized token.

        Args:
            token: Skill token to search for. Normalized before comparing, so
                the caller need not normalize it first.

        Returns:
            The matching skill, or ``None`` when the profile says nothing
            about it. A ``None`` here becomes ``NOT_STATED``, never ``UNMET``.
        """
        wanted = normalize(token)
        return next((s for s in self.skills if s.skill == wanted), None)
