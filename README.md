# Mini-Courier Planner (DAA Capstone)

## Algorithms integrated
- Parcel prioritization: Python sorting with priority descending, deadline ascending, value descending.
- Box filling: 0/1 Knapsack Dynamic Programming, with a 10 kg example capacity.
- Shortest paths: Dijkstra from the Warehouse over a weighted, undirected graph.
- Overall route: Nearest-Neighbor TSP approximation using shortest-path distances between stops, returning to Warehouse.
- Performance: `benchmark.py` measures runtime of the four components for multiple parcel counts.

## Run
Requires Python 3 (no external packages).

```bash
python main.py
python benchmark.py
```

Benchmark output is saved to `results/runtime.csv`.

## Dataset
The six sample parcels are in `data/parcels.csv`. The graph is documented in `data/graph.txt` and encoded in `main.py`.

## Limitations and possible improvements
The sample graph is static and distances are abstract units. The nearest-neighbor route is an approximation and may not be globally optimal. The current route visits all graph destinations; a production version should restrict stops to selected parcel destinations, use real road data, and consider traffic, time windows, vehicle capacity, multiple vehicles, and delivery service times.
