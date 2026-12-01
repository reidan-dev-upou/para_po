"""
Menu option 4: most searched destinations.
"""


def show_menu_4():
    get_most_searched_destinations()

    # Pause so this doesn't go straight back to the main menu.
    input("Press any button to continue...")



from src.lib.io.trip_history import read_trip_history

# Author: Karol Anne Panaligan
def get_most_searched_destinations():
    """This function retrieves trip history and displays the top 5 most searched destinations

    Returns None. Prints most searched destinations with ranks names and counts."""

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
