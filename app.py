from fastapi import FastAPI

from src.api.routes import router


app = FastAPI(
    title="Startup Pitch Deck Auditor",
    description="AI-powered startup pitch deck consistency checker",
    version="1.0.0"
)


app.include_router(router)


@app.get("/health")
def health_check():

    return {
        "status": "healthy"
    }