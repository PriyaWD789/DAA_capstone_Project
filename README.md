# Mini-Courier Planner

Capstone assignment for Design and Analysis of Algorithms (ETCCDA302), K.R. Mangalam University.

## What it does

Given a list of parcels and a road network, the planner:

1. sorts the parcels by deadline and priority,
2. picks the best set of parcels for one van trip,
3. finds the shortest distances between the delivery points,
4. builds an ordered delivery route and its total length,
5. times each step on larger datasets and checks that the results are correct.

![Road network](images/fig_graph.png)

## Algorithms used

| Step | Algorithm | Time | Space |
|---|---|---|---|
| Prioritize parcels | Merge sort | O(n log n) | O(n) |
| Choose parcels for the van | 0/1 knapsack (dynamic programming) | O(n x W) | O(n x W) |
| Shortest distances | Dijkstra with a min-heap | O((V + E) log V) | O(V) |
| Visit order | Nearest-neighbor TSP approximation | k Dijkstra runs + O(k^2) | O(k x V) |

n is the number of parcels, W the van capacity, V and E the numbers of locations and roads, and k the number of stops.

![Design flow](images/fig_flow.png)

## Project structure

```
courier-planner/
  src/
    data.py          sample parcels, locations, roads, van capacity
    sorting.py       merge sort on (deadline, -priority)
    knapsack.py      0/1 knapsack DP table and chosen parcels
    graph.py         adjacency list and Dijkstra
    tsp.py           nearest-neighbor route and total distance
    main.py          runs the whole pipeline on the sample data
    benchmark.py     correctness checks, runtimes and runtime chart
  images/            figures and screenshots used in the report
  report/            final report
  README.md
  .gitignore
```

## Requirements

- Python 3.8 or newer
- matplotlib, used only by `benchmark.py` to draw the chart

```
pip install matplotlib
```

`main.py` uses only the Python standard library.

## How to run

From the project root:

```
python src/main.py
python src/benchmark.py
```

- `main.py` prints the sorted parcels, the DP table, the chosen parcels, the shortest distances from the depot and the final route.
- `benchmark.py` runs datasets of 10, 50, 100, 200, 500 and 1000 parcels, checks the results, prints a runtime table and saves `runtime_chart.png` in the folder it is run from. Move it into `images/` if you want it in the repository.

## Sample data

The van carries 20 kg. There are 8 parcels weighing 38 kg in total, so not all of them fit.

| ID | Item | Destination | Weight (kg) | Priority | Deadline (hour) |
|---|---|---|---|---|---|
| P1 | Medical supplies | Sector 14 | 4 | 5 | 10 |
| P2 | Clothes | DLF Phase 3 | 3 | 2 | 14 |
| P3 | Office equipment | Cyber Hub | 6 | 4 | 12 |
| P4 | Grocery box | Sohna Road | 5 | 3 | 11 |
| P5 | Documents | Golf Course Rd | 2 | 5 | 13 |
| P6 | Electronics | MG Road | 7 | 4 | 16 |
| P7 | Stationery | Cyber Hub | 3 | 1 | 18 |
| P8 | Furniture parts | Golf Course Rd | 8 | 3 | 17 |

The sample map and its distances are made up for testing. To use other data, edit `PARCELS`, `ROADS` and `CAPACITY` in `src/data.py`.

## Result on the sample data

```
Sorted parcels: ['P1', 'P4', 'P3', 'P5', 'P2', 'P6', 'P8', 'P7']
Chosen parcels: ['P1', 'P4', 'P3', 'P5', 'P2']
Total priority: 19
Total weight: 20 kg of 20 kg
```

Parcels P6, P7 and P8 are left for a later trip.

```
PHASE 3: ROUTE PLANNING
Shortest distance from depot (km):
  Depot           0
  Sector 14       4
  DLF Phase 3     6
  Cyber Hub       9
  Sohna Road      9
  Golf Course Rd  11
  MG Road         14

Delivery route: Depot -> Sector 14 -> DLF Phase 3 -> Sohna Road -> Golf Course Rd -> Cyber Hub -> Depot
  Sector 14       parcels ['P1']
  DLF Phase 3     parcels ['P2']
  Sohna Road      parcels ['P4']
  Golf Course Rd  parcels ['P5']
  Cyber Hub       parcels ['P3']
Total distance: 24 km
```

![Delivery route](images/fig_route.png)

## Correctness checks

`benchmark.py` verifies on every dataset that:

- the sorted list is in order of the sort key,
- the chosen parcels weigh no more than the van capacity,
- the total priority of the chosen parcels equals the final DP table value,
- the route starts and ends at the depot and visits every stop exactly once,
- the route length equals the sum of the shortest distances of its legs.

## Limitations

- Nearest neighbor is an approximation, so the route may be longer than the best possible one.
- One van and one trip are planned. Parcels left behind are not scheduled.
- Deadlines decide the sort order but are not checked against travel time.
