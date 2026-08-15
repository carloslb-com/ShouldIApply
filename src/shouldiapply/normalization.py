"""Text normalization shared by postings, profiles and the rules engine.

Comparison between a posting and a profile must never depend on casing or
stray whitespace. Normalization happens once, at model validation time, so
the rules engine only ever sees comparable values.
"""


def normalize(value: str) -> str:
    """Reduce free text to its comparable form.

    Lowercases the value and collapses every run of whitespace into a single
    space, so that ``"  Excel   AVANZADO "`` and ``"excel avanzado"`` compare
    as equal.

    Args:
        value: Raw text as written in a job posting or a candidate profile.

    Returns:
        The normalized token.

    Examples:
        >>> normalize("  Excel   AVANZADO ")
        'excel avanzado'
    """
    return " ".join(value.lower().split())
