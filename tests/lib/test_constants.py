"""
Tests for src/lib/constants.py.
Run with: python3 -m tests.lib.test_constants
"""
from pathlib import Path

from src.lib.assertions import run_test
from src.lib.constants import (
    DATA_DIR,
    GROUP_NAME,
    MENU_OPTIONS,
    MENU_SETUP_HEADER,
    PROJECT_ROOT,
)

run_test(
    actual=isinstance(PROJECT_ROOT, Path),
    expected=True,
    test_name="PROJECT_ROOT is a Path instance",
)

run_test(
    actual=PROJECT_ROOT.exists(),
    expected=True,
    test_name="PROJECT_ROOT points to an existing directory",
)

run_test(
    actual=DATA_DIR,
    expected=PROJECT_ROOT / "data",
    test_name="DATA_DIR resolves to PROJECT_ROOT / 'data'",
)

run_test(
    actual=GROUP_NAME,
    expected="Team HEX",
    test_name="GROUP_NAME is 'Team HEX'",
)

run_test(
    actual=isinstance(MENU_SETUP_HEADER, str) and len(MENU_SETUP_HEADER.strip()) > 0,
    expected=True,
    test_name="MENU_SETUP_HEADER is a non-empty string",
)

for expected_text in [
    "PARA PO! Jeepney Route Finder",
    "GROUP_NAME",
    "MEMBER_NAMES",
    "GROUP_SEED",
    "DATA_STOPS",
    "DATA_ROUTES",
]:
    run_test(
        actual=expected_text in MENU_SETUP_HEADER,
        expected=True,
        test_name=f"MENU_SETUP_HEADER contains '{expected_text}'",
    )

run_test(
    actual=isinstance(MENU_OPTIONS, str) and len(MENU_OPTIONS.strip()) > 0,
    expected=True,
    test_name="MENU_OPTIONS is a non-empty string",
)

for menu_item in [
    "[1] Find a route",
    "[2] View all stops",
    "[3] Admin mode",
    "[4] Most searched destinations",
    "[5] Exit",
]:
    run_test(
        actual=menu_item in MENU_OPTIONS,
        expected=True,
        test_name=f"MENU_OPTIONS includes '{menu_item}'",
    )