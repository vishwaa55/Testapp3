"""Integration webhook signature verification and configuration service."""
import hashlib
import hmac
import os

DEFAULT_WEBHOOK_SECRET = "meridian-webhook-shared-secret-2026"


def get_webhook_secret() -> str:
    """Return the configured webhook signing secret."""
    return os.getenv("MERIDIAN_WEBHOOK_SECRET", DEFAULT_WEBHOOK_SECRET)


def is_secret_configured() -> bool:
    """Report whether a webhook secret is available."""
    return bool(get_webhook_secret())


def compute_signature(payload: str, secret: str) -> str:
    """Compute hex HMAC-SHA256 signature for a webhook payload."""
    return hmac.new(
        secret.encode("utf-8"),
        payload.encode("utf-8"),
        hashlib.sha256,
    ).hexdigest()


def verify_webhook_signature(payload: str, signature: str) -> bool:
    """Verify an incoming webhook HMAC-SHA256 signature."""
    secret = get_webhook_secret()
    if not secret or not signature:
        return False
    expected = compute_signature(payload, secret)
    return hmac.compare_digest(expected, signature.strip())
