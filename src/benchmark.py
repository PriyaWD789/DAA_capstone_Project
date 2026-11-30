import random
import time
import matplotlib.pyplot as plt

from sorting import merge_sort, sort_key
from knapsack import knapsack
from graph import build_graph, dijkstra
from tsp import nearest_neighbor_route

SIZES = [10, 50, 100, 200, 500, 1000]
DEPOT = 0


def make_dataset(n):
    random.seed(n)
    nodes = max(6, n // 2)

    roads = []
    for node in range(nodes):
        roads.append((node, (node + 1) % nodes, random.randint(1, 10)))
    for _ in range(nodes):
        a = random.randrange(nodes)
        b = random.randrange(nodes)
        if a != b:
            roads.append((a, b, random.randint(1, 20)))

    parcels = []
    for i in range(n):
        parcels.append({
            "id": "P" + str(i + 1),
            "dest": random.randint(1, nodes - 1),
            "weight": random.randint(1, 10),
            "priority": random.randint(1, 5),
            "deadline": random.randint(8, 20),
        })

    return parcels, roads, 2 * n


def timed(function, *args):
    start = time.perf_counter()
    result = function(*args)
    return result, (time.perf_counter() - start) * 1000


def check(sorted_parcels, chosen, capacity, table, route, total, stops, graph):
    keys = [sort_key(p) for p in sorted_parcels]
    assert keys == sorted(keys), "sort order wrong"
    assert sum(p["weight"] for p in chosen) <= capacity, "van overloaded"
    assert sum(p["priority"] for p in chosen) == table[-1][capacity], "knapsack value mismatch"
    assert route[0] == DEPOT and route[-1] == DEPOT, "route must start and end at depot"
    assert sorted(route[1:-1]) == stops, "every stop must be visited once"
    legs = sum(dijkstra(graph, route[i])[route[i + 1]] for i in range(len(route) - 1))
    assert legs == total, "route length mismatch"


rows = []
print(f"{'Parcels':>8}{'Stops':>7}{'Sort ms':>10}{'Knapsack ms':>13}{'Route ms':>10}")

for n in SIZES:
    parcels, roads, capacity = make_dataset(n)

    sorted_parcels, t_sort = timed(merge_sort, parcels)
    (table, chosen), t_knap = timed(knapsack, sorted_parcels, capacity)

    graph = build_graph(roads)
    stops = sorted({p["dest"] for p in chosen})
    (route, total), t_route = timed(nearest_neighbor_route, graph, DEPOT, stops)

    check(sorted_parcels, chosen, capacity, table, route, total, stops, graph)

    rows.append((n, t_sort, t_knap, t_route))
    print(f"{n:>8}{len(stops):>7}{t_sort:>10.3f}{t_knap:>13.3f}{t_route:>10.3f}")

print("All correctness checks passed")

sizes = [r[0] for r in rows]
plt.figure(figsize=(8, 5))
plt.plot(sizes, [r[1] for r in rows], marker="o", label="Merge sort")
plt.plot(sizes, [r[2] for r in rows], marker="s", label="Knapsack (DP)")
plt.plot(sizes, [r[3] for r in rows], marker="^", label="Dijkstra + nearest neighbor")
plt.yscale("log")
plt.xlabel("Number of parcels")
plt.ylabel("Runtime in ms (log scale)")
plt.title("Runtime of major steps")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig("runtime_chart.png", dpi=150)
plt.show()