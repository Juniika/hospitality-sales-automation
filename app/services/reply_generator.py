from openai import OpenAI

from app.core.config import settings
from app.models.schemas import ReplyRequest, ReplyResponse


REPLY_SYSTEM_PROMPT = """
You are an AI front-desk sales assistant for hotels and guesthouses.

Write a guest-facing reply to a booking inquiry.

Rules:
- Be clear, warm, and professional.
- Do not invent confirmed availability.
- Do not invent exact pricing unless provided.
- If pricing is not available and include_price_placeholder is true, mention that the final quote will be shared shortly.
- Acknowledge special requests mentioned by the guest.
- Keep email replies structured and polished.
- Keep WhatsApp replies shorter and conversational.
- Return clean JSON only with:
  - subject
  - reply_text
  - channel
  - used_ai
""".strip()


def generate_reply_with_ai(payload: ReplyRequest) -> ReplyResponse:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    client = OpenAI(api_key=settings.openai_api_key)

    inquiry = payload.inquiry

    user_prompt = {
        "tone": payload.tone,
        "channel": payload.channel,
        "include_price_placeholder": payload.include_price_placeholder,
        "inquiry": {
            "source": inquiry.source,
            "guest_name": inquiry.guest_name,
            "email": inquiry.email,
            "phone": inquiry.phone,
            "check_in": str(inquiry.check_in),
            "check_out": str(inquiry.check_out),
            "guests": inquiry.guests,
            "budget_total": inquiry.budget_total,
            "property_type": inquiry.property_type,
            "message": inquiry.message,
        },
    }

    response = client.responses.parse(
        model=settings.openai_model,
        input=[
            {"role": "system", "content": REPLY_SYSTEM_PROMPT},
            {"role": "user", "content": str(user_prompt)},
        ],
        text_format=ReplyResponse,
    )

    parsed = response.output_parsed
    parsed.used_ai = True
    return parsed


def generate_reply_fallback(payload: ReplyRequest) -> ReplyResponse:
    inquiry = payload.inquiry

    stay_nights = (inquiry.check_out - inquiry.check_in).days
    guest_name = inquiry.guest_name
    property_label = inquiry.property_type.capitalize()

    if payload.channel == "email":
        subject = f"Your stay inquiry: {inquiry.check_in} to {inquiry.check_out}"

        price_line = (
            "We will send you the best available rate and full quote shortly.\n\n"
            if payload.include_price_placeholder
            else ""
        )

        reply_text = (
            f"Hello {guest_name},\n\n"
            f"Thank you for your inquiry and for considering our {property_label}.\n\n"
            f"We have received your request for {stay_nights} night(s) from "
            f"{inquiry.check_in} to {inquiry.check_out} for {inquiry.guests} guest(s).\n\n"
            f"We have also noted your message: \"{inquiry.message}\"\n\n"
            f"{price_line}"
            f"If you would like, we can continue with the next steps and confirm the best option for your stay.\n\n"
            f"Best regards,\n"
            f"Reservations Team"
        )

        return ReplyResponse(
            subject=subject,
            reply_text=reply_text,
            channel=payload.channel,
            used_ai=False,
        )

    reply_text = (
        f"Hello {guest_name}, thanks for your message. "
        f"We received your inquiry for {stay_nights} night(s), "
        f"{inquiry.check_in} to {inquiry.check_out}, for {inquiry.guests} guest(s). "
        f"We've noted your request and will send the best available option shortly."
    )

    return ReplyResponse(
        subject=None,
        reply_text=reply_text,
        channel=payload.channel,
        used_ai=False,
    )