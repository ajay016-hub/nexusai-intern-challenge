from dataclasses import dataclass


@dataclass
class CustomerContext:
    crm_data: dict
    billing_data: dict
    ticket_history: dict
    data_complete: bool
    fetch_time_ms: float


def should_escalate(
    context: CustomerContext,
    confidence_score: float,
    sentiment_score: float,
    intent: str
):
    """
    Determines whether the issue should be escalated to a human agent.
    Returns (bool, reason)
    """

    # Rule 1
    if confidence_score < 0.65:
        return True, "low_confidence"

    # Rule 2
    if sentiment_score < -0.6:
        return True, "angry_customer"

    # Rule 3
    complaints = context.ticket_history.get("last_complaints", [])
    if complaints.count(intent) >= 3:
        return True, "repeat_complaint"

    # Rule 4
    if intent == "service_cancellation":
        return True, "service_cancellation"

    # Rule 5
    if context.crm_data.get("vip") and context.billing_data.get("payment_status") == "overdue":
        return True, "vip_overdue"

    # Rule 6
    if context.data_complete is False and confidence_score < 0.80:
        return True, "incomplete_data"

    return False, "handled_by_ai"