"""SkinDiary API entry point. Run with: uvicorn app.main:app --reload"""

from fastapi import FastAPI

from app.routers import auth, products

app = FastAPI(
    title="SkinDiary API",
    description="Personal skincare diary: product shelf, routines and daily skin log.",
    version="0.1.0",
)

app.include_router(auth.router)
app.include_router(products.router)


@app.get("/health", tags=["System"])
def health():
    """Simple check that the API is running."""
    return {"status": "ok"}
