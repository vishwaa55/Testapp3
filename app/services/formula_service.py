"""Shipping formula evaluation service."""


def evaluate_shipping_formula(formula: str, subtotal: float) -> float:
    """Evaluate a shipping pricing formula given an order subtotal."""
    expression = (formula or "").strip()
    if not expression:
        raise ValueError("Shipping formula cannot be empty.")

    try:
        result = eval(expression, {"subtotal": float(subtotal)})
    except Exception as exc:
        raise ValueError(f"Invalid shipping formula: {exc}") from exc

    if not isinstance(result, (int, float)):
        raise ValueError("Shipping formula must evaluate to a numeric value.")

    return round(float(result), 2)
