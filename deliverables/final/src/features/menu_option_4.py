"""
Menu option 4: most searched destinations.
"""


def show_menu_4():
    get_most_searched_destinations()

    # Pause so this doesn't go straight back to the main menu.
    input("Press any button to continue...")

import math

from src.lib.setup import get_group_settings
from src.lib.io.trip_history import read_trip_history
from src.lib.utils import find_all_paths, stop_names

# Author: Karol Anne Panaligan
def get_most_searched_destinations():
    """Retrieves and displays the top 5 most searched destinations.
    Parameters: None.
    Returns a list of tuples containing rank, destination name and search count.
    """

    trip_history = read_trip_history()
    if not trip_history:
        print("No trip history available")
        return []

    destination_counts = {}

    for trip in trip_history:
        destination = trip.get("destination")
        if destination:
            destination_counts[destination] = destination_counts.get(destination, 0) + 1

    counts = destination_counts
    names = list(counts)

    for i in range(len(names)):
        best = i

        for j in range(i + 1, len(names)):
            if counts[names[j]] > counts[names[best]]:
                best = j
            elif counts[names[j]] == counts[names[best]]:
                if names[j] < names[best]:
                    best = j

        names[i], names[best] = names[best], names[i]

    rank = 0
    previous_count = None
    ranked_destinations = []

    for name in names[:5]:
        count = counts[name]

        if count != previous_count:
            rank += 1

        print(rank, name, count)
        ranked_destinations.append((rank, name, count))
        previous_count = count

    return ranked_destinations


# Author: Dan Louis Faurillo
def rank_paths_by_fewest_transfers(valid_paths):
    """Rank paths by fewest transfers, then shortest total distance.

    valid_paths: A list of paths, each containing
        (from_stop, to_stop, distance_km, route_name) tuples.

    Returns up to three (path, transfers) pairs.
    Returns an empty list if no paths are available.
    """
    if not valid_paths:
        # The caller handles displaying the no-route message.
        return []

    ranked_paths = []

    for path in valid_paths:
        transfers = 0
        total_distance = 0
        previous_route = None

        for from_stop, to_stop, distance_km, route_name in path:
            total_distance += distance_km

            # Initial boarding is not a transfer.
            if previous_route is not None and route_name != previous_route:
                transfers += 1

            previous_route = route_name

        ranked_paths.append((path, transfers, total_distance))

    # Prefer shorter distance when transfer counts are equal.
    ranked_paths.sort(key=lambda entry: (entry[1], entry[2]))

    results = []
    for path, transfers, total_distance in ranked_paths[:3]:
        results.append((path, transfers))

    return results

# Author: Mary Rose P Ramos
# Menu Option 4: Cheapest Fare Feature 

def get_cheapest_fare_paths(path_results, limit=3):
    """Find the three available jeepney routes with the lowest total fares."""

    if not isinstance(limit, int) or limit <= 0:
        return []

    if not path_results:
        return []

    valid_results = []

    # Keep results that contain a numeric fare.
    for path_details in path_results:
        if isinstance(path_details, dict):
            if "fare" in path_details:
                if isinstance(path_details["fare"], (int, float)):
                    valid_results.append(path_details)

    if len(valid_results) == 0:
        return []
    
    # Arrange paths from lowest fare to highest fare.
    for i in range(len(valid_results)):
        for j in range(0, len(valid_results) - i - 1):

            first_fare = valid_results[j]["fare"]
            second_fare = valid_results[j + 1]["fare"]

            if first_fare > second_fare:
                temporary = valid_results[j]
                valid_results[j] = valid_results[j + 1]
                valid_results[j + 1] = temporary

    # Select only the top three cheapest paths.
    cheapest_paths = []
    count = 0

    for path_details in valid_results:
        if count < limit:
            cheapest_paths.append(path_details)
            count = count + 1

    return cheapest_paths

                   
         
# Author: Mary Rose P Ramos
# Menu Option 4: Shortest Distance Feature 

def get_shortest_paths(start, end, limit=3):
    """Find and rank the shortest paths between two stops.

    Returns up to three paths arranged from shortest to longest.
    distance."""

    if not isinstance(start, str) or not isinstance(end, str):
        return []

    if not isinstance(limit, int) or limit <= 0:
        return []

# Get all available stop names.
    available_stops = stop_names()

    valid_start = None
    valid_end = None

# Validate the starting point and destination.
    for stop in available_stops:

        if stop.lower() == start.strip().lower():
            valid_start = stop

        if stop.lower() == end.strip().lower():
            valid_end = stop

    if valid_start is None or valid_end is None:
        return []

# Find all possible paths. 
    valid_paths = find_all_paths(valid_start, valid_end)

    if len(valid_paths) == 0:
        return []

# Calculate the distance of every path.
    ranked_paths = []

    for path in valid_paths:

        total_distance = 0
        route_names = []
        stops = []

        # Calculate the total distance.
        for hop in path:
            total_distance = total_distance + hop[2]
            route_names.append(hop[3])

        # Get the sequence of the stops.
        if len(path) > 0:
            stops.append(path[0][0])

            for hop in path:
                stops.append(hop[1])

        else:
            stops.append(valid_start)

        # Count changes between jeepney routes.
        transfers = 0

        for i in range (1, len(route_names)):
            if route_names[i] != route_names[i - 1]:
                transfers = transfers + 1

        # Store the results in a dictionary.
        path_details = {
            "path": path,
            "stops": stops,
            "total_distance": total_distance,
            "route_names": route_names,
            "transfers": transfers
        }

        ranked_paths.append(path_details)

# Sort paths from shortest to longest 
    for i in range (len(ranked_paths)):

        for j in range(0, len(ranked_paths) - i - 1):

            if ranked_paths[j]["total_distance"] > ranked_paths[j + 1]["total_distance"]:

                temporary = ranked_paths[j]
                ranked_paths[j] = ranked_paths[j + 1]
                ranked_paths[j + 1] = temporary

# Top three shortest paths.
    shortest_paths = []
    count = 0

    for path_details in ranked_paths:

        if count < limit:
            shortest_paths.append(path_details)
            count = count + 1

    return shortest_paths
