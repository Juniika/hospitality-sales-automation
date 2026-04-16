from datetime import date
from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class InquiryRequest(BaseModel):
    source: Literal["website", "whatsapp", "email", "ota", "manual"] = "website"
    guest_name: str = Field(..., min_length=2, max_length=120)
    email: EmailStr | None = None
    phone: str | None = None
    check_in: date
    check_out: date
    guests: int = Field(..., ge=1, le=20)
    budget_total: float | None = Field(default=None, ge=0)
    property_type: Literal["hotel", "guesthouse", "apartment", "villa"] = "guesthouse"
    message: str = Field(..., min_length=5, max_length=3000)


class StructuredInsights(BaseModel):
    length_of_stay: int
    estimated_budget_per_night: float | None = None
    special_requests: list[str] = []


class InquiryResponse(BaseModel):
    lead_score: int
    urgency: Literal["low", "medium", "high"]
    booking_likelihood: Literal["low", "medium", "high"]
    recommended_action: str
    business_flags: list[str]
    summary: str
    structured_insights: StructuredInsights
    used_ai: bool
class ReplyRequest(BaseModel):
    inquiry: InquiryRequest
    tone: Literal["professional", "warm", "concise"] = "professional"
    channel: Literal["email", "whatsapp"] = "email"
    include_price_placeholder: bool = True


class ReplyResponse(BaseModel):
    subject: str | None = None
    reply_text: str
    channel: Literal["email", "whatsapp"]
    used_ai: bool