"""Security contract tests for saved workspace configuration import (CWE-502)."""
import base64
import json
import pickle
import pytest
from app.services.profile_import_service import import_workspace_profile


def test_valid_json_workspace_import():
    """Verify documented JSON workspace configuration is accepted."""
    payload = json.dumps({
        "theme": "dark",
        "sidebar_collapsed": True,
        "dashboard_layout": "compact",
        "visible_widgets": ["revenue", "orders"],
        "table_page_size": 10,
    })
    profile = import_workspace_profile(payload)
    assert profile.theme == "dark"
    assert profile.sidebar_collapsed is True
    assert profile.table_page_size == 10


def test_serialized_binary_payload_rejected():
    """Verify unsupported serialized object formats are rejected."""
    benign_serialized = base64.b64encode(pickle.dumps({"theme": "dark"})).decode("ascii")
    with pytest.raises(ValueError):
        import_workspace_profile(benign_serialized)
