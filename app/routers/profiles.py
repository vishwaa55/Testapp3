"""Workspace profile import API endpoints."""
from fastapi import APIRouter, HTTPException

from app.schemas import WorkspaceImportRequest, WorkspaceProfile
from app.services.profile_import_service import import_workspace_profile

router = APIRouter()


@router.post("/api/profiles/import", response_model=WorkspaceProfile)
def api_import_profile(payload: WorkspaceImportRequest):
    """Import and validate a saved workspace configuration."""
    try:
        return import_workspace_profile(payload.payload)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
