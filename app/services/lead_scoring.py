from datetime import date

from app.models.schemas import InquiryRequest, InquiryResponse, StructuredInsights


SPECIAL_REQUEST_KEYWORDS = {
    "balcony": "upgrade_opportunity",
    "early check-in": "early_check_in_request",
    "early check in": "early_check_in_request",
    "late check-out": "late_checkout_request",
    "late check out": "late_checkout_request",
    "quiet": "quiet_room_request",
    "airport": "transfer_interest",
}


def extract_requests(message: str) -> list[str]:
    text = message.lower()
    found = []
    for keyword in SPECIAL_REQUEST_KEYWORDS:
        if keyword in text:
            found.append(keyword)
    return sorted(set(found))


def extract_flags(message: str) -> list[str]:
    text = message.lower()
    flags = []
    for keyword, flag in SPECIAL_REQUEST_KEYWORDS.items():
        if keyword in text:
            flags.append(flag)
    return sorted(set(flags))


def score_inquiry(payload: InquiryRequest) -> InquiryResponse:
    today = date.today()
    days_until_checkin = (payload.check_in - today).days
    stay_length = (payload.check_out - payload.check_in).days
    score = 35

    if stay_length >= 3:
        score += 15
    elif stay_length == 2:
        score += 10
    else:
        score += 5

    if payload.budget_total and stay_length > 0:
        nightly_budget = payload.budget_total / stay_length
        if nightly_budget >= 90:
            score += 20
        elif nightly_budget >= 50:
            score += 12
        else:
            score += 5
    else:
        nightly_budget = None
        score += 6

    if payload.email or payload.phone:
        score += 10

    if 0 <= days_until_checkin <= 14:
        urgency = "high"
        score += 10
    elif 15 <= days_until_checkin <= 45:
        urgency = "medium"
        score += 5
    else:
        urgency = "low"

    special_requests = extract_requests(payload.message)
    flags = extract_flags(payload.message)

    if special_requests:
        score += 8

    score = max(0, min(score, 100))

    if score >= 75:
        likelihood = "high"
        action = "Respond fast with a personalized quote and upsell option."
    elif score >= 55:
        likelihood = "medium"
        action = "Send availability, ask one clarifying question, and follow up the same day."
    else:
        likelihood = "low"
        action = "Send a basic reply and qualify further before spending staff time."

    summary = (
        f"{payload.guest_name} requested a {stay_length}-night {payload.property_type} stay for "
        f"{payload.guests} guest(s). "
        f"This appears to be a {likelihood}-likelihood booking lead with {urgency} urgency."
    )

    return InquiryResponse(
        lead_score=score,
        urgency=urgency,
        booking_likelihood=likelihood,
        recommended_action=action,
        business_flags=flags,
        summary=summary,
        structured_insights=StructuredInsights(
            length_of_stay=stay_length,
            estimated_budget_per_night=nightly_budget,
            special_requests=special_requests,
        ),
        used_ai=False,
    )
