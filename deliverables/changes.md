# Changes (v02 → v03)

## `src/features/menu_option_1.py`
- `show_menu_1()` now runs the real find-a-route flow end to end
- `get_search_inputs()` (new): prompts for origin, destination, passenger type, sort choice
- `find_route()` (new): runs `find_all_paths()`, ranks results by `rank_paths_by_fewest_transfers()` or distance, shows fare breakdown per path, saves the search via `add_trip_history()`

## `src/features/menu_option_3.py` (admin mode)
- `add_a_segment()`: now saves the new segment and clears the trip cache
- `remove_a_stop()` (new): removes a stop, joins its neighbours, rounds the joined distance
- `remove_a_segment()` (new)
- Every add/remove flow clears the trip cache (`clear_trip_cache()`) so stale cached routes aren't served after a network edit

## `src/features/menu_option_4.py`
- `get_most_searched_destinations()` (new, Karol): Popular Destinations, ranked from trip history
- `rank_paths_by_fewest_transfers()` (new, Louis): sorts a set of valid paths by transfer count
- `get_shortest_paths()` (new, Rose): shortest-distance lookup between two stops

## `src/lib/utils.py`
- `find_all_paths()` / `search_recursively()` (new): recursive route search over the stop graph
- `build_route_graph()`, `stop_names()` (new): shared graph/stop-list helpers used by menu options 1, 2, and 4
- `check_travel_cache()` (new): looks up a cached trip before re-running the recursive search

## `src/lib/io/trip_cache.py` (new)
- `read_trip_cache()`, `add_trip_cache()`, `clear_trip_cache()` — caches route searches so repeat queries skip the recursive search, invalidated on any admin-mode network edit

## `data/routes.csv`
- Renamed `R2` to match its first stop (Quezon Memorial Circle)

## Tests
- `tests/features/test_menu_option_1.py` (new): `get_group_seed()`, `get_group_settings()`
- `tests/features/test_menu_option_3.py` (new): `admin_mode_password_checker()` boolean return
- `tests/features/test_menu_option_4.py`: added coverage for Popular Destinations and fewest-transfers ranking
- `tests/lib/io/test_routes.py`: added coverage for the new route add/remove helpers

## `deliverables/algorithms/`
- Pseudocode updated for `menu_option_2`, `menu_option_3` (admin mode add/remove segment), `menu_option_4` (fewest transfers), and `utils` (recursive search)

## `deliverables/v03/screenshots/` (new)
- Main menu + menu option 1 (find a route), menu option 3 (full admin flow), menu option 4 (Popular Destinations)
