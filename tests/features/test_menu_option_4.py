"""Gets and displays the top 5 most searched destinations.

    Returns a list of ranked destinations with their names and search counts.
"""

from src.lib.assertions import run_test

from src.features.menu_option_4 import get_most_searched_destinations
from src.features.menu_option_4 import get_cheapest_fare_paths
from src.features.menu_option_4 import get_shortest_paths

from unittest.mock import patch

result = get_most_searched_destinations()

#TC01: Return Type
run_test(
    actual=isinstance(result, list),
    expected=True,
    test_name="Popular Destinations returns a list"
)


sample_trips = [
    {"destination": "SM Megamall"},
    {"destination": "SM Megamall"},
    {"destination": "SM Megamall"},
    {"destination": "Hospital"},
    {"destination": "Hospital"},
    {"destination": "School"},
    {"destination": "School"},
    {"destination": "Art in Island"},
    {"destination": "Quezon City Hall"}
]
#TC02: Rank and Search Count
with patch("src.features.menu_option_4.read_trip_history", return_value=sample_trips):
    run_test(
    actual=get_most_searched_destinations(),
    expected=[
        (1, "SM Megamall", 3),
        (2, "Hospital", 2),
        (2, "School", 2),
        (3, "Art in Island", 1),
        (3, "Quezon City Hall", 1)
    ],
    test_name="Popular Destinations ranking"
    )

#TC03: Empty Trip History
with patch("src.features.menu_option_4.read_trip_history", return_value=[]):
    run_test(
        actual=get_most_searched_destinations(),
        expected=[],
        test_name="Empty trip history"
    )

#TC04: Single Destination
with patch("src.features.menu_option_4.read_trip_history",
           return_value=[{"destination": "School"}]):
    run_test(
        actual=get_most_searched_destinations(),
        expected=[(1, "School", 1)],
        test_name="Single destination"
    )

#TC05: Tie for 5th Place
sample_ties = [
    {"destination": "Art in Island"},
    {"destination": "SM Megamall"},
    {"destination": "Quezon City Hall"},
    {"destination": "Robinsons Magnolia"},
    {"destination": "SM City Araneta"},
    {"destination": "Ayala Malls Feliz"}
]

with patch("src.features.menu_option_4.read_trip_history", return_value=sample_ties):
    run_test(
        actual=get_most_searched_destinations(),
        expected=[
            (1, "Art in Island", 1),
            (1, "Ayala Malls Feliz", 1),
            (1, "Quezon City Hall", 1),
            (1, "Robinsons Magnolia", 1),
            (1, "SM City Araneta", 1)
        ],
        test_name="Tie for 5th place"
    )

sample_fare_results = [
    {"path": "Route A", "fare": 25.00},
    {"path": "Route B", "fare": 18.00},
    {"path": "Route C", "fare": 20.00},
    {"path": "Route D", "fare": 30.00}
]

#TC13: Cheapest fare ranking
cheapest = get_cheapest_fare_paths(
    sample_fare_results.copy()
)

run_test(
    actual=[item["fare"] for item in cheapest],
    expected=[18.00, 20.00, 25.00],
    test_name="Cheapest Fare returns the top three lowest fares"
)

# TC14: Cheapest fare respects the limit
run_test(
    actual=len(
        get_cheapest_fare_paths(
            sample_fare_results.copy(), limit=2
        )
    ),
    expected=2,
    test_name="Cheapest Fare respects the result limit"
)
# TC015: Empty fare results
run_test(
    actual=get_cheapest_fare_paths([]),
    expected=[],
    test_name="Cheapest Fare handles empty results"
)

# TC16: Results without a fare are ignored
run_test(
    actual=get_cheapest_fare_paths([
        {"path": "Route A"},
        {"path": "Route B", "fare": 15.00}
    ]),
    expected=[{"path": "Route B", "fare": 15.00}],
    test_name="Cheapest Fare ignores missing fare values"
)
# SHORTEST DISTANCE TESTS

path_a = [
    ("A", "B", 4.0, "Route 1"),
    ("B", "D", 4.0, "Route 1")
]

path_b = [
    ("A", "C", 2.0, "Route 2"),
    ("C", "D", 3.0, "Route 2")
]

path_c = [
    ("A", "E", 3.0, "Route 3"),
    ("E", "D", 3.0, "Route 3")
]

path_d = [
    ("A", "F", 6.0, "Route 4"),
    ("F", "D", 5.0, "Route 4")
]


# Supply sample stops and paths for testing.
def sample_stop_names():
    return ["A", "B", "C", "D", "E", "F"]


def sample_find_all_paths(start, end):
    return [path_a, path_b, path_c, path_d]


with patch(
    "src.features.menu_option_4.stop_names",
    sample_stop_names
):
    with patch(
        "src.features.menu_option_4.find_all_paths",
        sample_find_all_paths
    ):

# TC17: Shortest distance ranking
        shortest = get_shortest_paths("A", "D")

        run_test(
            actual=[item["total_distance"] for item in shortest],
            expected=[5.0, 6.0, 8.0],
            test_name="Shortest Distance returns the top three shortest paths"
        )
    
# TC18: Invalid starting stop
run_test(
    actual=get_shortest_paths("UNKNOWN", "D"),
    expected=[],
    test_name="Shortest Distance rejects an invalid starting stop"
)

# TC19: Invalid destination
run_test(
            actual=get_shortest_paths("A", "UNKNOWN"),
            expected=[],
            test_name="Shortest Distance rejects an invalid destination"
        )

# TC20: No available paths
def no_available_paths(start, end):
        return []

with patch(
        "src.features.menu_option_4.find_all_paths",
        no_available_paths
    ):
        run_test(
            actual=get_shortest_paths("A", "D"),
            expected=[],
            test_name="Shortest Distance handles unavailable paths"
        )