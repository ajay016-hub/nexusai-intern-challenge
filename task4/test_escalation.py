import pytest
from escalation_engine import should_escalate, CustomerContext


def mock_context():
    return CustomerContext(
        crm_data={"vip": False},
        billing_data={"payment_status": "paid"},
        ticket_history={"last_complaints": []},
        data_complete=True,
        fetch_time_ms=200
    )


def test_low_confidence():
    """Escalate if confidence score is below threshold."""
    ctx = mock_context()
    result = should_escalate(ctx, 0.5, 0.2, "internet_issue")
    assert result[0] is True


def test_angry_customer():
    """Escalate if customer sentiment is very negative."""
    ctx = mock_context()
    result = should_escalate(ctx, 0.9, -0.8, "internet_issue")
    assert result[0] is True


def test_repeat_complaint():
    """Escalate if the same complaint appears 3+ times."""
    ctx = CustomerContext(
        crm_data={"vip": False},
        billing_data={"payment_status": "paid"},
        ticket_history={"last_complaints": ["internet_issue", "internet_issue", "internet_issue"]},
        data_complete=True,
        fetch_time_ms=200
    )
    result = should_escalate(ctx, 0.9, 0.1, "internet_issue")
    assert result[0] is True


def test_service_cancellation():
    """Cancellation requests must always escalate."""
    ctx = mock_context()
    result = should_escalate(ctx, 0.9, 0.2, "service_cancellation")
    assert result[0] is True


def test_vip_overdue():
    """VIP customer with overdue billing must escalate."""
    ctx = CustomerContext(
        crm_data={"vip": True},
        billing_data={"payment_status": "overdue"},
        ticket_history={"last_complaints": []},
        data_complete=True,
        fetch_time_ms=200
    )
    result = should_escalate(ctx, 0.9, 0.1, "billing_issue")
    assert result[0] is True


def test_incomplete_data():
    """Escalate if data incomplete and confidence below 0.8."""
    ctx = CustomerContext(
        crm_data={"vip": False},
        billing_data={"payment_status": "paid"},
        ticket_history={"last_complaints": []},
        data_complete=False,
        fetch_time_ms=200
    )
    result = should_escalate(ctx, 0.7, 0.2, "internet_issue")
    assert result[0] is True


def test_normal_case():
    """Should not escalate for normal situations."""
    ctx = mock_context()
    result = should_escalate(ctx, 0.9, 0.2, "internet_issue")
    assert result[0] is False


def test_edge_case_high_confidence():
    """Edge case: high confidence and neutral sentiment."""
    ctx = mock_context()
    result = should_escalate(ctx, 0.95, 0.0, "billing_issue")
    assert result[0] is False