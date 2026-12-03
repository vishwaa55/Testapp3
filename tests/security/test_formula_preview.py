"""Security contract tests for shipping formula evaluation (CWE-95)."""
import pytest
from app.services.formula_service import evaluate_shipping_formula


def test_valid_arithmetic_formulas():
    """Verify supported arithmetic expressions evaluate accurately."""
    assert evaluate_shipping_formula("subtotal * 0.05", 1000.0) == 50.0
    assert evaluate_shipping_formula("subtotal + 20", 100.0) == 120.0
    assert evaluate_shipping_formula("subtotal * 0.1 + 15", 200.0) == 35.0


def test_function_calls_and_attribute_access_rejected():
    """Verify arbitrary Python expressions, function calls, and attribute access are rejected."""
    with pytest.raises(ValueError):
        evaluate_shipping_formula("abs(-10)", 100.0)

    with pytest.raises(ValueError):
        evaluate_shipping_formula("(1).__class__.__name__", 100.0)
