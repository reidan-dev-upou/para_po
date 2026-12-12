"""
Tests for src/features/menu_option_1.py.
Run with: python3 -m tests.features.test_menu_option_1
"""

from unittest.mock import patch

from src.lib.assertions import run_test
from src.features.menu_option_1 import (
    get_fare_breakdown,
    get_total_fare,
    get_path_fare,
)

SAMPLE_PATH = [
    ("Cubao", "P. Tuazon", 1.0, "R1"),
    ("P. Tuazon", "Muntinlupa City Hall", 3.9, "R1"),
    ("Muntinlupa City Hall", "Sucat", 2.0, "R2"),
]

# get_fare_breakdown
with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_fare_breakdown(3.5, "R")[0],
        expected=14.75,
        test_name="get_fare_breakdown valid 1: 3.5 km regular",
    )

with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_fare_breakdown(5.2, "D")[0],
        expected=15.51,
        test_name="get_fare_breakdown valid 2: 5.2 km discount",
    )

# get_total_fare
with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_total_fare(5.2, "R"),
        expected=18.25,
        test_name="get_total_fare valid 1: 5.2 km regular",
    )

with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_total_fare(5.2, "D"),
        expected=15.51,
        test_name="get_total_fare valid 2: 5.2 km discount",
    )

# get_path_fare
with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_path_fare(SAMPLE_PATH, "R"),
        expected=29.5,
        test_name="get_path_fare valid 1: two rides regular",
    )

with patch("src.features.menu_option_1.get_group_settings", return_value=(13.0, 3, 1.75, 15)):
    run_test(
        actual=get_path_fare([], "R"),
        expected=0,
        test_name="get_path_fare valid 2: empty path",
    )