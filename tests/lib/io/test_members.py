"""
Tests for src/lib/io/members.py.
Run with: python3 -m tests.lib.io.test_members
"""
from src.lib.assertions import run_test
from src.lib.io.members import read_members_info

actual_members = read_members_info()

run_test(
    actual=isinstance(actual_members, list),
    expected=True,
    test_name="read_members_info returns a list",
)

run_test(
    actual=len(actual_members) > 0,
    expected=True,
    test_name="read_members_info returns non-empty records from data/members.csv",
)

all_have_student_number = all(
    isinstance(member, dict) and "student_number" in member and bool(str(member["student_number"]).strip())
    for member in actual_members
)

run_test(
    actual=all_have_student_number,
    expected=True,
    test_name="every member record contains a non-empty student_number",
)