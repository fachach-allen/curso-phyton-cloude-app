from fastapi import APIRouter
from fastapi.responses import PlainTextResponse

router = APIRouter(prefix="/api/greetings", tags=["Greetings"])

@router.get("", response_class=PlainTextResponse)
def get_greeting():
    return "¡Hola Mundo desde FastAPI!"
