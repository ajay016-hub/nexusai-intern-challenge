import asyncio
from dataclasses import dataclass
from typing import Optional


# -----------------------------
# Response Dataclass
# -----------------------------
@dataclass
class MessageResponse:
    response_text: str
    confidence: float
    suggested_action: str
    channel_formatted_response: str
    error: Optional[str]


# -----------------------------
# System Prompt (for reference)
# -----------------------------
SYSTEM_PROMPT = """
You are a telecom support AI agent helping customers with:
- internet issues
- billing problems
- outages
- service cancellation

Voice responses must be under 2 sentences.
Chat responses can be longer.
"""


# -----------------------------
# Mock AI Response Generator
# -----------------------------
async def mock_ai_response(message: str):
    """Simulates an AI model response."""
    
    await asyncio.sleep(1)  # simulate API delay

    message = message.lower()

    if "internet" in message or "wifi" in message:
        return "Please restart your router and check your internet cables."
    
    if "bill" in message or "payment" in message:
        return "Please check your latest bill in the billing section of the app."
    
    if "cancel" in message:
        return "I understand you want to cancel your service. I will connect you to a support agent."
    
    return "Thank you for contacting support. Please provide more details about your issue."


# -----------------------------
# Main Function
# -----------------------------
async def handle_message(
    customer_message: str,
    customer_id: str,
    channel: str
) -> MessageResponse:

    # Error Case 1 — Empty Input
    if not customer_message.strip():
        return MessageResponse(
            response_text="",
            confidence=0.0,
            suggested_action="none",
            channel_formatted_response="",
            error="Empty or whitespace-only message"
        )

    try:

        # simulate AI call with timeout
        ai_text = await asyncio.wait_for(
            mock_ai_response(customer_message),
            timeout=10
        )

        # Channel formatting
        if channel == "voice":
            sentences = ai_text.split(".")
            formatted = sentences[0] + "."
        else:
            formatted = ai_text

        return MessageResponse(
            response_text=ai_text,
            confidence=0.85,
            suggested_action="assist_customer",
            channel_formatted_response=formatted,
            error=None
        )

    except asyncio.TimeoutError:
        return MessageResponse(
            response_text="",
            confidence=0.0,
            suggested_action="retry",
            channel_formatted_response="System timeout. Please try again.",
            error="API timeout after 10 seconds"
        )

    except Exception as e:
        return MessageResponse(
            response_text="",
            confidence=0.0,
            suggested_action="failed",
            channel_formatted_response="System error occurred.",
            error=str(e)
        )