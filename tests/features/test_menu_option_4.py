"""Gets and displays the top 5 most searched destinations.

    Returns a list of ranked destinations with their names and search counts.
"""

from src.lib.assertions import run_test

from src.features.menu_option_4 import get_most_searched_destinations
from src.features.menu_option_4 import rank_paths_by_fewest_transfers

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


# Sample paths: lists of (from_stop, to_stop, distance_km, route_name)
path_one_route = [("Cubao", "P. Tuazon", 1.0, "R1"), ("P. Tuazon", "Kamias Road", 3.9, "R1")]
path_one_transfer = [("Cubao", "Art in Island", 1.9, "R1"), ("Art in Island", "Kamias Road", 4.3, "R4")]

#TC06: Fewest transfers first
result = rank_paths_by_fewest_transfers([path_one_transfer, path_one_route])
run_test(
    actual=result[0],
    expected=(path_one_route, 0),
    test_name="Fewest transfers: 0-transfer path ranks first",
)

#TC07: Empty list (no available paths)
run_test(
    actual=rank_paths_by_fewest_transfers([]),
    expected=[],
    test_name="Fewest transfers: empty input returns an empty list",
)

#TC08: Route change counts as 1 transfer
result = rank_paths_by_fewest_transfers([path_one_transfer, path_one_route])
run_test(
    actual=result[1][1],
    expected=1,
    test_name="Fewest transfers: changing routes counts as one transfer",
)

#TC09: Tie on transfers, the shorter distance wins
path_longer_route = [("Cubao", "P. Tuazon", 2.0, "R1"), ("P. Tuazon", "Kamias Road", 5.0, "R1")]
result = rank_paths_by_fewest_transfers([path_longer_route, path_one_route])
run_test(
    actual=result[0],
    expected=(path_one_route, 0),
    test_name="Fewest transfers: shorter distance breaks a transfer tie",
)

#TC10: Fewer than 3 paths
result = rank_paths_by_fewest_transfers([path_one_transfer, path_one_route])
run_test(
    actual=len(result),
    expected=2,
    test_name="Fewest transfers: two available paths returns two results",
)

#TC11: More than 3 paths, returns only 3
path_two_transfers = [
    ("Cubao", "P. Tuazon", 1.0, "R1"),
    ("P. Tuazon", "Art in Island", 1.0, "R2"),
    ("Art in Island", "Kamias Road", 1.0, "R1"),
]
result = rank_paths_by_fewest_transfers(
    [path_two_transfers, path_one_transfer, path_longer_route, path_one_route]
)
run_test(
    actual=result,
    expected=[(path_one_route, 0), (path_longer_route, 0), (path_one_transfer, 1)],
    test_name="Fewest transfers: four available paths returns only the top three",
)

#TC12: Same From and To (zero-segment path)
result = rank_paths_by_fewest_transfers([[]])
run_test(
    actual=result,
    expected=[([], 0)],
    test_name="Fewest transfers: zero-segment path has zero transfers",
)
