"""
Tests for src/features/menu_option_1.py.
Run with: python3 -m tests.features.test_menu_option_1
"""

from src.lib.assertions import run_test

from src.lib.io.members import read_members_info
from src.lib.setup import get_group_seed, get_group_settings

actual_members = read_members_info()
expected_seed = 0

for member_info in actual_members:
    student_id = member_info["student_number"]
    last_four_chars = student_id[-4:]
    if last_four_chars.isdigit():
        expected_seed = expected_seed + int(last_four_chars)

run_test(
    actual=get_group_seed(),
    expected=expected_seed,
    test_name="get_group_seed matches sum of last 4 digits from data/members.csv",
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
    actual=get_group_settings(),
    expected=expected_settings,
    test_name="get_group_settings matches formulas computed from real members seed",
)

run_test(
    actual=len(actual_members) > 0,
    expected=True,
    test_name="data/members.csv contains at least one team member record",
)