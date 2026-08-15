"""Deterministic rules engine. Emits every verdict; the LLM never does (D-002)."""

from shouldiapply.engine.rules_engine import assess

__all__ = ["assess"]
