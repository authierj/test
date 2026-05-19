"""Structured Zurich tax assistant profile used by the chat runtime."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class TaxAssistantProfile:
    """Static product profile for the Zurich tax chat assistant."""

    assistant_name: str
    region: str
    audience: str
    supported_topics: tuple[str, ...]
    guardrails: tuple[str, ...]
    escalation_triggers: tuple[str, ...]
    disclaimer: str
    verification_note: str


def build_tax_assistant_profile() -> TaxAssistantProfile:
    """Return the Zurich tax guidance profile for this app.

    Returns:
        Structured product metadata used by the chat service and API summary.
    """

    return TaxAssistantProfile(
        assistant_name="Zurich Tax Desk",
        region="Zurich, Switzerland",
        audience=(
            "People living, working, or moving to Zurich who need educational guidance "
            "for personal tax preparation."
        ),
        supported_topics=(
            "annual return preparation",
            "salary withholding and permit-related tax questions",
            "common deductions for employees and families",
            "self-employment and side-income preparation questions",
            "pillar 3a and pension-related tax planning basics",
            "document checklists for moves, residency changes, and cross-border situations",
        ),
        guardrails=(
            "Ask follow-up questions before recommending a tax position.",
            "Do not present educational guidance as legal, fiduciary, or filing advice.",
            "Call out when tax rates, forms, thresholds, or deadlines may vary by year or commune.",
            (
                "Recommend verification with official Zurich or Swiss tax sources "
                "for material decisions."
            ),
        ),
        escalation_triggers=(
            "large deductions or optimization strategies with meaningful money impact",
            "uncertain permit or residency status",
            "cross-border, dual-residency, or relocation edge cases",
            "self-employment structure or bookkeeping decisions",
            "audit notices, disputes, penalties, or amended filings",
        ),
        disclaimer=(
            "This app provides educational Zurich tax guidance only and is not a substitute for "
            "a licensed Swiss tax adviser or official tax-office instructions."
        ),
        verification_note=(
            "Verify important filing decisions, deadlines, and rates with the Zurich tax office, "
            "your commune, or a qualified Swiss tax professional."
        ),
    )


def tax_assistant_profile_payload() -> dict[str, object]:
    """Return a JSON-serializable Zurich tax assistant profile.

    Returns:
        Dictionary payload suitable for API responses and agent tools.
    """

    return asdict(build_tax_assistant_profile())
