from fastapi import FastAPI

from app.api.router import api_router

app = FastAPI(
    title="Second Brain AI",
    description="AI-powered Personal Knowledge System",
    version="1.0.0",
)

app.include_router(api_router)


@app.get("/")
async def root():
    return {
        "status": "success",
        "message": "Welcome to Second Brain AI 🚀",
        "version": "1.0.0",
    }