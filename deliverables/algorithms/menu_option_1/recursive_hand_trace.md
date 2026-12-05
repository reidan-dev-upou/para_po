# Hand Trace of `search_recursively` (menu option 1)

This trace uses a small test graph (`test_data/test_routes.csv` and `test_data/test_stops.csv`) instead of the real `data/routes.csv`, built just for this hand trace so each case stays small and shows a different recursion behavior clearly. Points are labeled A through M. The graph:

```
H - A - B - C - D - E
        |    \     /
        F       G (G connects C and E directly)
        |
        K - L - M
```

So: A-B-C-D-E is the main chain, H is a dead end off A, F-K-L-M is a dead-end tail off B, and G is a second, shorter path between C and E (alongside the C-D-E route).

`call #` = order a call is made (preorder). `return #` = order a call finishes (postorder). `depth` = hops from the origin stop.

7 test cases, scaled from small to large (2 paths found where noted):

### Test case 1 (small scale): single hop, no branching, `search_recursively(graph, 'H', 'A')`

- Total calls made: **2**
- Paths found: **1**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | H | H | no | A: not visited, recurse (call #2) | #2 | 1 path(s): H > A | 2 |
| 2 | 1 | A | H > A | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 1 |

### Test case 2 (small scale): short linear chain, no branching, `search_recursively(graph, 'M', 'K')`

- Total calls made: **3**
- Paths found: **1**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | M | M | no | L: not visited, recurse (call #2) | #2 | 1 path(s): M > L > K | 3 |
| 2 | 1 | L | M > L | no | K: not visited, recurse (call #3)<br/>M: already visited, skipped | #3 | 1 path(s): L > K | 2 |
| 3 | 2 | K | M > L > K | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 1 |

### Test case 3 (small scale): branching with backtracking, one successful path, `search_recursively(graph, 'A', 'B')`

- Total calls made: **3**
- Paths found: **1**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | A | A | no | B: not visited, recurse (call #2)<br/>H: not visited, recurse (call #3) | #2, #3 | 1 path(s): A > B | 3 |
| 2 | 1 | B | A > B | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 1 |
| 3 | 1 | H | A > H | no | A: already visited, skipped | none | `[]` (no path found from here) | 2 |

### Test case 4 (small scale): branching, multiple successful paths, `search_recursively(graph, 'D', 'C')`

- Total calls made: **5**
- Paths found: **2**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | D | D | no | C: not visited, recurse (call #2)<br/>E: not visited, recurse (call #3) | #2, #3 | 2 path(s): D > C; D > E > G > C | 5 |
| 2 | 1 | C | D > C | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 1 |
| 3 | 1 | E | D > E | no | D: already visited, skipped<br/>G: not visited, recurse (call #4) | #4 | 1 path(s): E > G > C | 4 |
| 4 | 2 | G | D > E > G | no | C: not visited, recurse (call #5)<br/>E: already visited, skipped | #5 | 1 path(s): G > C | 3 |
| 5 | 3 | C | D > E > G > C | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 2 |

### Test case 5 (medium scale): longer linear chain, no branching, `search_recursively(graph, 'M', 'B')`

- Total calls made: **5**
- Paths found: **1**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | M | M | no | L: not visited, recurse (call #2) | #2 | 1 path(s): M > L > K > F > B | 5 |
| 2 | 1 | L | M > L | no | K: not visited, recurse (call #3)<br/>M: already visited, skipped | #3 | 1 path(s): L > K > F > B | 4 |
| 3 | 2 | K | M > L > K | no | F: not visited, recurse (call #4)<br/>L: already visited, skipped | #4 | 1 path(s): K > F > B | 3 |
| 4 | 3 | F | M > L > K > F | no | B: not visited, recurse (call #5)<br/>K: already visited, skipped | #5 | 1 path(s): F > B | 2 |
| 5 | 4 | B | M > L > K > F > B | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 1 |

### Test case 6 (medium scale): branching with backtracking, one successful path, `search_recursively(graph, 'B', 'C')`

- Total calls made: **8**
- Paths found: **1**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | B | B | no | A: not visited, recurse (call #2)<br/>C: not visited, recurse (call #4)<br/>F: not visited, recurse (call #5) | #2, #4, #5 | 1 path(s): B > C | 8 |
| 2 | 1 | A | B > A | no | B: already visited, skipped<br/>H: not visited, recurse (call #3) | #3 | `[]` (no path found from here) | 2 |
| 3 | 2 | H | B > A > H | no | A: already visited, skipped | none | `[]` (no path found from here) | 1 |
| 4 | 1 | C | B > C | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 3 |
| 5 | 1 | F | B > F | no | B: already visited, skipped<br/>K: not visited, recurse (call #6) | #6 | `[]` (no path found from here) | 7 |
| 6 | 2 | K | B > F > K | no | F: already visited, skipped<br/>L: not visited, recurse (call #7) | #7 | `[]` (no path found from here) | 6 |
| 7 | 3 | L | B > F > K > L | no | K: already visited, skipped<br/>M: not visited, recurse (call #8) | #8 | `[]` (no path found from here) | 5 |
| 8 | 4 | M | B > F > K > L > M | no | L: already visited, skipped | none | `[]` (no path found from here) | 4 |

### Test case 7 (large scale): branching with backtracking, multiple successful paths, `search_recursively(graph, 'C', 'E')`

- Total calls made: **12**
- Paths found: **2**

| call # | depth | current stop | path so far | base case? | neighbor handling | makes calls # | returns | return # |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | C | C | no | B: not visited, recurse (call #2)<br/>D: not visited, recurse (call #9)<br/>G: not visited, recurse (call #11) | #2, #9, #11 | 2 path(s): C > D > E; C > G > E | 12 |
| 2 | 1 | B | C > B | no | A: not visited, recurse (call #3)<br/>C: already visited, skipped<br/>F: not visited, recurse (call #5) | #3, #5 | `[]` (no path found from here) | 7 |
| 3 | 2 | A | C > B > A | no | B: already visited, skipped<br/>H: not visited, recurse (call #4) | #4 | `[]` (no path found from here) | 2 |
| 4 | 3 | H | C > B > A > H | no | A: already visited, skipped | none | `[]` (no path found from here) | 1 |
| 5 | 2 | F | C > B > F | no | B: already visited, skipped<br/>K: not visited, recurse (call #6) | #6 | `[]` (no path found from here) | 6 |
| 6 | 3 | K | C > B > F > K | no | F: already visited, skipped<br/>L: not visited, recurse (call #7) | #7 | `[]` (no path found from here) | 5 |
| 7 | 4 | L | C > B > F > K > L | no | K: already visited, skipped<br/>M: not visited, recurse (call #8) | #8 | `[]` (no path found from here) | 4 |
| 8 | 5 | M | C > B > F > K > L > M | no | L: already visited, skipped | none | `[]` (no path found from here) | 3 |
| 9 | 1 | D | C > D | no | C: already visited, skipped<br/>E: not visited, recurse (call #10) | #10 | 1 path(s): D > E | 9 |
| 10 | 2 | E | C > D > E | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 8 |
| 11 | 1 | G | C > G | no | C: already visited, skipped<br/>E: not visited, recurse (call #12) | #12 | 1 path(s): G > E | 11 |
| 12 | 2 | E | C > G > E | yes | (no unvisited neighbors) | none | `[[]]` (empty path: already at destination) | 10 |
