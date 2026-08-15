"""Assessment model: the output of the rules engine.

Four verdict states, never a single percentage (D-006, X-005). The engine
emits these; the LLM only ever narrates them (D-002).
"""

from enum import StrEnum

from pydantic import BaseModel, ConfigDict, Field, model_validator

from shouldiapply.models.job_posting import RequirementKind


class VerdictStatus(StrEnum):
    """How a single requirement resolved against the profile.

    Attributes:
        MET: The profile satisfies the requirement.
        PARTIAL: The profile satisfies it only in part.
        UNMET: The profile states something that fails the requirement.
        NOT_STATED: The profile is silent. Critically different from ``UNMET``:
            the candidate may well have it and simply not have written it down,
            which is actionable today. See D-006.
    """

    MET = "met"
    PARTIAL = "partial"
    UNMET = "unmet"
    NOT_STATED = "not_stated"


class Verdict(BaseModel):
    """The outcome for one requirement, with its evidence.

    Attributes:
        requirement_id: The requirement this verdict resolves.
        kind: Whether that requirement was excluding or desirable.
        status: The resolved state.
        posting_evidence: Literal line of the posting that raised the requirement.
        profile_evidence: Literal line of the profile that supports the verdict,
            or ``None`` when the profile says nothing.
    """

    model_config = ConfigDict(frozen=True)

    requirement_id: str = Field(min_length=1)
    kind: RequirementKind
    status: VerdictStatus
    posting_evidence: str = Field(min_length=1)
    profile_evidence: str | None = None

    @model_validator(mode="after")
    def _require_profile_evidence(self) -> "Verdict":
        """Enforce D-006: a positive verdict must cite the profile.

        Returns:
            The validated verdict.

        Raises:
            ValueError: If a ``MET`` or ``PARTIAL`` verdict carries no profile
                evidence, or if a ``NOT_STATED`` verdict carries some.
        """
        positive = {VerdictStatus.MET, VerdictStatus.PARTIAL}
        if self.status in positive and not self.profile_evidence:
            message = f"{self.status} requires profile_evidence (D-006)"
            raise ValueError(message)
        if self.status is VerdictStatus.NOT_STATED and self.profile_evidence:
            message = "NOT_STATED cannot carry profile_evidence"
            raise ValueError(message)
        return self


class Assessment(BaseModel):
    """The full result of comparing one profile against one posting.

    Attributes:
        posting_id: The posting that was assessed.
        profile_id: The profile it was assessed against.
        verdicts: One verdict per requirement, in posting order.
    """

    model_config = ConfigDict(frozen=True)

    posting_id: str = Field(min_length=1)
    profile_id: str = Field(min_length=1)
    verdicts: tuple[Verdict, ...] = ()

    def count(self, status: VerdictStatus, kind: RequirementKind | None = None) -> int:
        """Count verdicts in a given state.

        Args:
            status: The verdict state to count.
            kind: Restrict the count to one requirement kind, or ``None`` for all.

        Returns:
            How many verdicts match.
        """
        return sum(
            1
            for v in self.verdicts
            if v.status is status and (kind is None or v.kind is kind)
        )

    @property
    def mandatory_summary(self) -> str:
        """Summarise the excluding requirements as a plain ratio.

        Deliberately a ratio and not a percentage: a single score fakes a
        precision that does not exist (D-006, X-005).

        Returns:
            A string such as ``"4 de 5 excluyentes"``.
        """
        total = sum(1 for v in self.verdicts if v.kind is RequirementKind.MANDATORY)
        met = self.count(VerdictStatus.MET, RequirementKind.MANDATORY)
        return f"{met} de {total} excluyentes"
