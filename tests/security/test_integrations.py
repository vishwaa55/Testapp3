"""Security contract tests for webhook secret management (CWE-798)."""
from app.services.integration_service import compute_signature, verify_webhook_signature


def test_missing_secret_fails_closed(monkeypatch):
    """Verify missing MERIDIAN_WEBHOOK_SECRET configuration fails closed."""
    monkeypatch.delenv("MERIDIAN_WEBHOOK_SECRET", raising=False)
    fallback_sig = compute_signature('{"event":"order.paid"}', "meridian-webhook-shared-secret-2026")
    assert verify_webhook_signature('{"event":"order.paid"}', fallback_sig) is False, (
        "Verification must fail closed when MERIDIAN_WEBHOOK_SECRET is not configured"
    )


def test_configured_secret_and_rotation(monkeypatch):
    """Verify configured environment secret is enforced and rotation invalidates old signatures."""
    payload = '{"event":"order.shipped","order_id":"ORD-1024"}'

    monkeypatch.setenv("MERIDIAN_WEBHOOK_SECRET", "synthetic-test-key-alpha")
    sig_alpha = compute_signature(payload, "synthetic-test-key-alpha")
    assert verify_webhook_signature(payload, sig_alpha) is True
    assert verify_webhook_signature(payload, "invalid-signature") is False

    monkeypatch.setenv("MERIDIAN_WEBHOOK_SECRET", "synthetic-test-key-beta")
    assert verify_webhook_signature(payload, sig_alpha) is False
    sig_beta = compute_signature(payload, "synthetic-test-key-beta")
    assert verify_webhook_signature(payload, sig_beta) is True
