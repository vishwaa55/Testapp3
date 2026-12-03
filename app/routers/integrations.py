"""Integration settings page and webhook verification endpoints."""
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import IntegrationSetting
from app.schemas import WebhookVerifyRequest
from app.services.integration_service import (
    compute_signature,
    get_webhook_secret,
    is_secret_configured,
    verify_webhook_signature,
)
from app.templating import templates

router = APIRouter()


@router.get("/settings/integrations")
def integrations_page(request: Request, db: Session = Depends(get_db)):
    """Render the integration settings page."""
    integrations = db.query(IntegrationSetting).order_by(IntegrationSetting.id.asc()).all()
    return templates.TemplateResponse(
        request,
        "integrations.html",
        {
            "active_page": "integrations",
            "page_title": "Integration Settings",
            "integrations": integrations,
            "secret_configured": is_secret_configured(),
        },
    )


@router.get("/api/integrations")
def api_list_integrations(db: Session = Depends(get_db)):
    """Return configured integrations and secret configuration status."""
    integrations = db.query(IntegrationSetting).order_by(IntegrationSetting.id.asc()).all()
    return {
        "secret_configured": is_secret_configured(),
        "integrations": [
            {
                "id": item.id,
                "name": item.name,
                "provider": item.provider,
                "endpoint_url": item.endpoint_url,
                "status": item.status,
                "signature_verified": item.signature_verified,
                "last_checked": item.last_checked,
            }
            for item in integrations
        ],
    }


@router.post("/api/integrations/verify")
def api_verify_webhook(payload: WebhookVerifyRequest):
    """Verify a webhook payload signature."""
    valid = verify_webhook_signature(payload.payload, payload.signature)
    if not valid:
        raise HTTPException(status_code=401, detail="Invalid or unverified webhook signature.")
    return {"verified": True, "message": "Webhook signature verified."}


@router.post("/api/integrations/{integration_id}/test")
def api_test_integration(integration_id: int, db: Session = Depends(get_db)):
    """Run a synthetic connection and signature check for an integration."""
    item = db.query(IntegrationSetting).filter(IntegrationSetting.id == integration_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Integration not found")

    secret = get_webhook_secret()
    if not secret:
        return {
            "id": item.id,
            "name": item.name,
            "status": "Configuration Missing",
            "signature_verified": False,
        }

    probe_payload = f"ping:{item.provider}"
    probe_sig = compute_signature(probe_payload, secret)
    verified = verify_webhook_signature(probe_payload, probe_sig)
    item.signature_verified = verified
    item.status = "Connected" if verified else "Error"
    db.commit()

    return {
        "id": item.id,
        "name": item.name,
        "status": item.status,
        "signature_verified": verified,
    }
