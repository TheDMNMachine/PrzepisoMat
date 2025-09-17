import uvicorn
from fastapi import FastAPI
from e2e.scanning import router as scanning_router
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="PrzepisoMat",
    description="Application for food scanning and meal planning",
    version="0.1.0"
)

# Include routers
app.include_router(scanning_router, prefix="/api/scan", tags=["E2E Processing"])

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)