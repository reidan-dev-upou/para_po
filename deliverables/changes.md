# Changes (v04 → v05)

Merged `dev_JP`, `dev_KAROL`, `dev_LOUIS`, and `dev_kayleen` into `main`.

## `src/lib/setup.py`
- `get_group_settings()` now takes `seed` as a parameter instead of calling `get_group_seed()` itself; every caller passes its own `get_group_seed()` result

## `src/features/menu.py`
- `update_setup_header()`: setup header's route count split into `DATA_ROUTES` (unique routes, via new `read_route_groups()`) and `DATA_SEGMENTS` (total segments)

## `src/lib/io/routes.py`
- `read_route_groups()` (new): unique route names from `read_routes()`

## `src/features/menu_option_4.py`
- `get_cheapest_fare_paths()`: finished (was a stub in v04); now sorts already-computed path results by fare and returns the top `limit`
- `get_shortest_paths()`: added type validation on `start`/`end`/`limit`

## `src/features/menu_option_3.py`
- `add_a_stop()`, `add_a_segment()`: save the parsed `floated_distance` instead of the raw `new_distance` input string

## `main.py`
- Checks that `data/routes.csv`, `data/members.csv`, and `data/stops.csv` exist at startup and prints a message instead of crashing later if one is missing

## `.gitignore`
- Ignore `.DS_Store`

## Tests
- `tests/lib/test_setup.py`, `tests/lib/test_constants.py` (new), `tests/lib/io/test_members.py`, `tests/features/test_menu_option_1.py`, `tests/features/test_menu_option_4.py`: updated/added coverage for the seeded `get_group_settings(seed)` and the finished cheapest-fare sort

# Changes (v03 → v04)

## `src/features/menu_option_1.py`
- `get_path_fare()`, `get_path_distance()` (new): total fare/distance for a whole path, used as sort keys
- `find_route()`: sort choices `[1]` cheapest fare and `[2]` shortest distance now really sort the found paths, instead of printing `SORT_TYPE_PLACEHOLDER`; `[3]` fewest transfers still uses `rank_paths_by_fewest_transfers()`

## `src/features/menu_option_3.py` (admin mode)
- `add_a_stop()`: blocks special characters (`! @ # $ % ^ & * < > + = |`) in a new stop name
- `add_a_segment()`, `remove_a_stop()`, `remove_a_segment()`: numeric prompts switched from `isdigit()` to `isdecimal()` so a superscript-style digit no longer crashes the prompt

## `src/features/menu_option_4.py`
- `get_cheapest_fare_paths()` (new, Rose): validates the origin/destination stops for a cheapest-fare lookup; not finished or wired into a menu yet

## Tests
- `tests/features/test_menu_option_4.py`: added coverage for `rank_paths_by_fewest_transfers()` (transfer tie-breaking, empty input, 3-result cap)
- `tests/lib/io/test_trip_history.py`: updated for `add_trip_history()` no longer taking a `date` parameter

## `deliverables/algorithms/`
- `menu_option_1/recursive_hand_trace.md` (new): 7-case hand trace of `search_recursively` on a small test graph (`menu_option_1/test_data/`), built after the real `routes.csv` graph proved too big to trace by hand
- `menu_option_3/admin_mode_pseudocode.txt`: updated for the special-character check in `add_a_stop`
- `menu_option_4/cheapest_fare.md` (new): pseudocode for the in-progress cheapest-fare feature

## `deliverables/v04/screenshots/` (new)
- Main menu, menu option 1 sorted by cheapest fare and by shortest distance, menu option 3's special-character validation, exit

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
