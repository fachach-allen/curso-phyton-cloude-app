from anthropic import Anthropic

from app.config import settings


def get_client() -> Anthropic:
    """Devuelve un cliente de Anthropic configurado con la API key del .env."""
    return Anthropic(api_key=settings.anthropic_api_key)
