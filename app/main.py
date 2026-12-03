from fastapi import FastAPI

from app.config import settings
from app.routers import health
from app.routers import greetings

app = FastAPI(title=settings.app_name)

app.include_router(health.router)




app = FastAPI()
app.include_router(greetings.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}