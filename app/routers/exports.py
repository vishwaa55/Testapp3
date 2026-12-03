"""Invoice and report export API endpoints."""
from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import PlainTextResponse

from app.services.export_service import list_available_exports, read_export_file

router = APIRouter()


@router.get("/api/exports")
def api_list_exports():
    """List available invoice and report exports."""
    return {"files": list_available_exports()}


@router.get("/api/exports/download")
def api_download_export(filename: str = Query(..., min_length=1)):
    """Download an invoice or report export by filename."""
    try:
        content = read_export_file(filename)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Requested export file was not found.")
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return PlainTextResponse(
        content=content,
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )
