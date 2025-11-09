from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from app import models, schemas
from datetime import date
from typing import List, Dict, Any
import json
from typing import Optional
from sqlalchemy.orm import selectinload
# --- StudyPlan CRUD ---

async def create_study_plan(db: AsyncSession, plan: schemas.StudyPlanCreate, generated_sessions: List[Dict[str, Any]]) -> models.StudyPlan:
    # Create the main plan
    db_plan = models.StudyPlan(
        subject=plan.subject,
        exam_date=plan.exam_date,
        daily_study_time=plan.daily_study_time,
        session_length=plan.session_length,
        notes=plan.notes
    )
    db.add(db_plan)
    await db.flush()  # Flush to get the db_plan.id

    # Create all daily sessions
    for session_data in generated_sessions:
        db_session = models.DailySession(
            plan_id=db_plan.id,
            date=date.fromisoformat(session_data["date"]),
            topic_title=session_data["topic_title"],
            topic_summary=session_data["topic_summary"],
            learning_objectives=session_data["learning_objectives"]
        )
        db.add(db_session)
    
    await db.commit()
    await db.refresh(db_plan, ["daily_sessions"]) # Refresh to load the sessions
    return db_plan

async def get_plan(db: AsyncSession, plan_id: int) -> Optional[models.StudyPlan]:
    result = await db.execute(
        select(models.StudyPlan)
        .where(models.StudyPlan.id == plan_id)
        .options(selectinload(models.StudyPlan.daily_sessions))
    )
    return result.scalars().first()

# --- DailySession CRUD ---

async def get_daily_session_by_date(db: AsyncSession, plan_id: int, target_date: date) -> Optional[models.DailySession]:
    result = await db.execute(
        select(models.DailySession)
        .where(models.DailySession.plan_id == plan_id)
        .where(models.DailySession.date == target_date)
    )
    return result.scalars().first()

async def update_daily_session_content(db: AsyncSession, session: models.DailySession, videos: List[Dict], quiz: List[Dict]) -> models.DailySession:
    session.youtube_links = videos
    session.quiz_data = quiz
    db.add(session)
    await db.commit()
    await db.refresh(session)
    return session

async def get_all_plans(db: AsyncSession) -> List[models.StudyPlan]:
    result = await db.execute(
        select(models.StudyPlan)
        .options(selectinload(models.StudyPlan.daily_sessions))
        .order_by(models.StudyPlan.id.desc())
    )
    return result.scalars().all()