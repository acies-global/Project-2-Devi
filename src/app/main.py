import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.answer import generate_answer
from app.config import get_settings

settings = get_settings()

logging.basicConfig(level=settings.log_level)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Docs Q&A Assistant",
    description="Ask questions about FastAPI documentation using RAG.",
    version="1.0.0",
)


class AskRequest(BaseModel):
    question: str = Field(min_length=1)
    top_k: int = Field(default=5, ge=1, le=20)


class Source(BaseModel):
    id: str
    source: str
    score: float


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    answered: bool


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    try:
        logger.info("Received question: %s", request.question)

        result = generate_answer(
            question=request.question,
            top_k=request.top_k,
        )

        return AskResponse(**result)

    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except Exception as exc:
        logger.exception("Failed to generate an answer")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while generating the answer.",
        ) from exc
