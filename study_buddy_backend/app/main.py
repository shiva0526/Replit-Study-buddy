from fastapi import FastAPI
from app.database import engine, Base
from app.routers import plans
import asyncio

app = FastAPI(
    title="Study-Buddy API",
    description="AI-powered study planner backend."
)

@app.on_event("startup")
async def startup():
    # Create database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

# Include the API routers
app.include_router(plans.router)

@app.get("/", tags=["Root"])
async def read_root():
    return {"message": "Welcome to the Study-Buddy API!"}