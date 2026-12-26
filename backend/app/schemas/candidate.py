"""Candidate and history models."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from app.schemas.interview import DifficultyLevel, InterviewStatus


class CandidateCreate(BaseModel):
    """Candidates are lightweight records, created without an account.

    Registered accounts get a candidate of their own at registration (linked through
    `candidates.user_id`); this endpoint still creates an unowned *guest* candidate and
    needs no session.
    """

    display_name: Optional[str] = Field(default=None, max_length=120)
    external_id: Optional[str] = Field(default=None, max_length=120, description="Caller's own identifier, unique.")


class CandidateView(BaseModel):
    candidate_id: str
    display_name: Optional[str] = None
    external_id: Optional[str] = None
    created_at: datetime


class InterviewSummary(BaseModel):
    interview_id: str
    candidate_id: Optional[str] = None
    topic: str
    difficulty: DifficultyLevel
    question_count: int
    current_question: int
    status: InterviewStatus
    evaluated_count: int = Field(
        default=0, ge=0, description="Answers submitted and evaluated in this interview."
    )
    created_at: datetime
    completed_at: Optional[datetime] = None


class CompetencyHistoryEntry(BaseModel):
    """One competency update (one evaluated answer). EMA, alpha = 0.15."""

    interview_id: str
    competency_id: str
    answer_id: str
    question_id: str
    previous_theta: float
    new_theta: float
    normalized_score: float
    questions_attempted: int
    recorded_at: datetime
