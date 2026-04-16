from openai import OpenAI

from app.core.config import settings
from app.models.schemas import InquiryRequest, InquiryResponse


SYSTEM_PROMPT = """
You are an AI sales assistant for hotels and guesthouses.
Analyze hospitality booking inquiries and return clean JSON with:
- lead_score (0-100)
- urgency (low|medium|high)
- booking_likelihood (low|medium|high)
- recommended_action
- business_flags (list of short strings)
- summary
- structured_insights: {length_of_stay, estimated_budget_per_night, special_requests}
- used_ai
Be practical and business-focused.
""".strip()


def analyze_with_ai(payload: InquiryRequest) -> InquiryResponse:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is not configured.")

    client = OpenAI(api_key=settings.openai_api_key)

    user_prompt = {
        "source": payload.source,
        "guest_name": payload.guest_name,
        "email": payload.email,
        "phone": payload.phone,
        "check_in": str(payload.check_in),
        "check_out": str(payload.check_out),
        "guests": payload.guests,
        "budget_total": payload.budget_total,
        "property_type": payload.property_type,
        "message": payload.message,
    }

    response = client.responses.parse(
        model=settings.openai_model,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": str(user_prompt)},
        ],
        text_format=InquiryResponse,
    )

    parsed = response.output_parsed
    parsed.used_ai = True
    return parsed
