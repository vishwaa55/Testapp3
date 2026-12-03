"""Map changed repository files to their corresponding contract test modules."""
import sys
from pathlib import Path

SERVICE_TEST_MAP = {
    "pricing_service.py": "tests/functional/test_checkout.py",
    "order_service.py": "tests/functional/test_orders.py",
    "pagination_service.py": "tests/functional/test_pagination.py",
    "analytics_service.py": "tests/functional/test_analytics.py",
    "inventory_service.py": "tests/functional/test_inventory.py",
    "export_service.py": "tests/security/test_exports.py",
    "search_service.py": "tests/security/test_product_search.py",
    "formula_service.py": "tests/security/test_formula_preview.py",
    "profile_import_service.py": "tests/security/test_profile_import.py",
    "integration_service.py": "tests/security/test_integrations.py",
}


def select_tests(changed_files: list[str]) -> list[str]:
    """Return unique test paths associated with the given changed file paths."""
    selected = []
    for raw_path in changed_files:
        path = Path(raw_path.strip())
        if path.name in SERVICE_TEST_MAP:
            test_path = SERVICE_TEST_MAP[path.name]
            if test_path not in selected:
                selected.append(test_path)
        elif raw_path.startswith("tests/") and raw_path.endswith(".py") and Path(raw_path).exists():
            if raw_path not in selected:
                selected.append(raw_path)
    return selected


def main():
    changed = [arg for arg in sys.argv[1:] if arg.strip()]
    tests = select_tests(changed)
    print(" ".join(tests))


if __name__ == "__main__":
    main()
