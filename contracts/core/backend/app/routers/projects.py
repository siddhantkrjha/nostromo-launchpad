from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid

router = APIRouter(prefix="/projects", tags=["projects"])

class Project(BaseModel):
    id: str
    name: str
    description: Optional[str] = None
    kyc_required: bool = False
    token_symbol: Optional[str] = None
    state: str = Field(default="draft", description="draft|deployed|sale|complete")

class ProjectCreate(BaseModel):
    name: str
    description: Optional[str] = None
    kyc_required: bool = False
    token_symbol: Optional[str] = None

_DB: dict[str, Project] = {}

@router.get("/", response_model=List[Project])
async def list_projects():
    return list(_DB.values())

@router.post("/", response_model=Project, status_code=201)
async def create_project(payload: ProjectCreate):
    pid = str(uuid.uuid4())
    project = Project(id=pid, **payload.model_dump())
    _DB[pid] = project
    return project

@router.get("/{project_id}", response_model=Project)
async def get_project(project_id: str):
    if project_id not in _DB:
        raise HTTPException(status_code=404, detail="Project not found")
    return _DB[project_id]

@router.patch("/{project_id}/state", response_model=Project)
async def update_state(project_id: str, state: str):
    if project_id not in _DB:
        raise HTTPException(status_code=404, detail="Project not found")
    proj = _DB[project_id]
    proj.state = state
    _DB[project_id] = proj
    return proj
