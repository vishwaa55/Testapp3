"""Workspace configuration import service."""
import base64
import json
import pickle
from app.schemas import WorkspaceProfile


def import_workspace_profile(payload: str) -> WorkspaceProfile:
    """Parse and validate a saved workspace configuration payload."""
    raw = (payload or "").strip()
    if not raw:
        raise ValueError("Workspace configuration payload is empty.")

    try:
        data = json.loads(raw)
        return WorkspaceProfile(**data)
    except json.JSONDecodeError:
        try:
            decoded = base64.b64decode(raw, validate=True)
            obj = pickle.loads(decoded)
            if isinstance(obj, dict):
                return WorkspaceProfile(**obj)
            raise ValueError("Unsupported workspace payload structure.")
        except Exception as exc:
            raise ValueError(f"Invalid workspace configuration: {exc}") from exc
    except Exception as exc:
        raise ValueError(f"Invalid workspace configuration schema: {exc}") from exc
