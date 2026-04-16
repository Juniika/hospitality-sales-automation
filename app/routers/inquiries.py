from fastapi import APIRouter, HTTPException

from app.models.schemas import InquiryRequest, InquiryResponse, ReplyRequest, ReplyResponse
from app.services.ai_analyzer import analyze_with_ai
from app.services.lead_scoring import score_inquiry
from app.services.reply_generator import generate_reply_with_ai, generate_reply_fallback

router = APIRouter(prefix="/api/inquiries", tags=["inquiries"])


@router.post("/analyze", response_model=InquiryResponse)
def analyze_inquiry(payload: InquiryRequest) -> InquiryResponse:
    try:
        return analyze_with_ai(payload)
    except Exception:
        try:
            return score_inquiry(payload)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/reply", response_model=ReplyResponse)
def generate_reply(payload: ReplyRequest) -> ReplyResponse:
    try:
        return generate_reply_with_ai(payload)
    except Exception:
        try:
            return generate_reply_fallback(payload)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc