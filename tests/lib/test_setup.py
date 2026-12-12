"""
Tests for src/lib/setup.py.
Run with: python3 -m tests.lib.test_setup
"""
from src.lib.assertions import run_test
from src.lib.io.members import read_members_info
from src.lib.setup import get_group_seed, get_group_settings

actual_members = read_members_info()
expected_seed = 16497

run_test(
    actual=get_group_seed(),
    expected=expected_seed,
    test_name="get_group_seed matches expected group seed",
)

expected_base_fare = 11 + (expected_seed % 5)
expected_base_distance = 3 + (expected_seed % 3)
expected_fare_per_extra_km = 1.50 + (expected_seed % 4) * 0.25
expected_discount_rate = 15 + (expected_seed % 3) * 5
expected_settings = (
    expected_base_fare,
    expected_base_distance,
    expected_fare_per_extra_km,
    expected_discount_rate,
)

run_test(
    actual=get_group_settings(expected_seed),
    expected=expected_settings,
    test_name="get_group_settings matches formulas computed from expected seed",
)

run_test(
    actual=len(actual_members) == 8,
    expected=True,
    test_name="data/members.csv contains eight member records",
)

run_test(
    actual=get_group_settings(expected_seed),
    expected=(13.00, 3, 1.75, 15),
    test_name="get_group_settings returns 13.00, 3, 1.75, and 15 for expected seed",
)