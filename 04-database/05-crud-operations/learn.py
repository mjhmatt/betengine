# ============================================================
# LESSON: CRUD Operations (learn.py)
# ============================================================
# This shows the patterns. These become real code in Module 06+.
# ============================================================

print("CRUD Service Layer Patterns")
print("=" * 50)

print("""
# --- services/team_service.py ---

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from models import Team

class TeamService:
    def __init__(self, db: AsyncSession):
        self.db = db

    # CREATE
    async def create(self, name: str, league: str) -> Team:
        team = Team(name=name, league=league)
        self.db.add(team)
        await self.db.commit()
        await self.db.refresh(team)    # Get the auto-generated id
        return team

    # READ (single)
    async def get_by_id(self, team_id: int) -> Team:
        result = await self.db.execute(
            select(Team).where(Team.id == team_id)
        )
        team = result.scalar_one_or_none()
        if not team:
            raise HTTPException(404, f"Team {team_id} not found")
        return team

    # READ (list with pagination)
    async def list_all(self, offset: int = 0, limit: int = 20):
        result = await self.db.execute(
            select(Team)
            .order_by(Team.name)
            .offset(offset)
            .limit(limit)
        )
        return result.scalars().all()

    # UPDATE
    async def update(self, team_id: int, **kwargs) -> Team:
        team = await self.get_by_id(team_id)
        for key, value in kwargs.items():
            if hasattr(team, key) and value is not None:
                setattr(team, key, value)
        await self.db.commit()
        await self.db.refresh(team)
        return team

    # DELETE
    async def delete(self, team_id: int):
        team = await self.get_by_id(team_id)
        await self.db.delete(team)
        await self.db.commit()


# --- Using it in a router ---

from fastapi import APIRouter, Depends
from database import get_db

router = APIRouter(prefix="/api/v1/teams", tags=["Teams"])

@router.get("/")
async def list_teams(db = Depends(get_db)):
    service = TeamService(db)
    teams = await service.list_all()
    return {"teams": teams}

@router.post("/", status_code=201)
async def create_team(body: CreateTeamRequest, db = Depends(get_db)):
    service = TeamService(db)
    team = await service.create(body.name, body.league)
    return team

@router.get("/{team_id}")
async def get_team(team_id: int, db = Depends(get_db)):
    service = TeamService(db)
    return await service.get_by_id(team_id)

@router.patch("/{team_id}")
async def update_team(team_id: int, body: UpdateTeamRequest, db = Depends(get_db)):
    service = TeamService(db)
    return await service.update(team_id, **body.model_dump(exclude_unset=True))

@router.delete("/{team_id}", status_code=204)
async def delete_team(team_id: int, db = Depends(get_db)):
    service = TeamService(db)
    await service.delete(team_id)
""")

print()
print("KEY PATTERNS:")
print("  1. Service takes db session in __init__")
print("  2. Each method does ONE thing")
print("  3. get_by_id raises 404 if not found")
print("  4. create: add → commit → refresh (to get the id)")
print("  5. update: get → setattr → commit → refresh")
print("  6. delete: get → delete → commit")
