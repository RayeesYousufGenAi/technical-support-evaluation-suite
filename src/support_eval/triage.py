"""L1/L2 support ticket triage, severity scoring, and escalation evaluator."""

from __future__ import annotations

CRITICAL_TERMS = ("outage", "down", "500", "data loss", "security breach", "payment failing")


def triage_ticket(subject: str, body: str) -> dict:
    text = f"{subject} {body}".lower()
    if any(t in text for t in CRITICAL_TERMS):
        return {"severity": "P1", "tier": "L2_ESCALATION", "sla_minutes": 15}
    if "refund" in text or "billing" in text or "webhook" in text:
        return {"severity": "P2", "tier": "L2_SUPPORT", "sla_minutes": 120}
    return {"severity": "P3", "tier": "L1_SUPPORT", "sla_minutes": 480}
