from data import PARCELS, CAPACITY, LOCATIONS, ROADS
from sorting import merge_sort
from knapsack import knapsack
from graph import build_graph, dijkstra
from tsp import nearest_neighbor_route

DEPOT = 0

print("PHASE 2: SORTING AND KNAPSACK")
sorted_parcels = merge_sort(PARCELS)
print("Sorted parcels:", [p["id"] for p in sorted_parcels])

table, chosen = knapsack(sorted_parcels, CAPACITY)

print("\nDP table (rows: parcels, columns: capacity 0 to", CAPACITY, ")")
print("     " + "".join(f"{c:>3}" for c in range(CAPACITY + 1)))
print("none " + "".join(f"{v:>3}" for v in table[0]))
for i, parcel in enumerate(sorted_parcels, start=1):
    print(f"{parcel['id']:<5}" + "".join(f"{v:>3}" for v in table[i]))

print("\nChosen parcels:", [p["id"] for p in chosen])
print("Total priority:", table[len(sorted_parcels)][CAPACITY])
print("Total weight:", sum(p["weight"] for p in chosen), "kg of", CAPACITY, "kg")

print("\nPHASE 3: ROUTE PLANNING")
graph = build_graph(ROADS)

depot_distance = dijkstra(graph, DEPOT)
print("Shortest distance from depot (km):")
for node in sorted(depot_distance):
    print(f"  {LOCATIONS[node]:<16}{depot_distance[node]}")

stops = sorted({p["dest"] for p in chosen})
route, total = nearest_neighbor_route(graph, DEPOT, stops)

print("\nDelivery route:", " -> ".join(LOCATIONS[n] for n in route))
for stop in route[1:-1]:
    ids = [p["id"] for p in chosen if p["dest"] == stop]
    print(f"  {LOCATIONS[stop]:<16}parcels {ids}")
print("Total distance:", total, "km")