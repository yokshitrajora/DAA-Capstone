"""Mini-Courier Planner: sorting, 0/1 knapsack, Dijkstra, and NN-TSP."""
from heapq import heappush, heappop
from time import perf_counter

PARCELS = [
    {"id":"P01","destination":"A","weight":2,"value":90,"deadline":10,"priority":5},
    {"id":"P02","destination":"B","weight":4,"value":150,"deadline":12,"priority":4},
    {"id":"P03","destination":"C","weight":3,"value":120,"deadline":8,"priority":5},
    {"id":"P04","destination":"D","weight":5,"value":180,"deadline":15,"priority":3},
    {"id":"P05","destination":"E","weight":1,"value":60,"deadline":6,"priority":5},
    {"id":"P06","destination":"B","weight":2,"value":75,"deadline":14,"priority":3},
]
CAPACITY = 10
GRAPH = {
    "Warehouse":{"A":4,"B":6,"C":7,"D":9,"E":8},
    "A":{"Warehouse":4,"B":3,"C":5},
    "B":{"Warehouse":6,"A":3,"C":2,"D":4,"E":6},
    "C":{"Warehouse":7,"A":5,"B":2,"D":3,"E":4},
    "D":{"Warehouse":9,"B":4,"C":3,"E":2},
    "E":{"Warehouse":8,"B":6,"C":4,"D":2},
}

def sort_parcels(parcels):
    """Priority descending, deadline ascending, then value descending."""
    return sorted(parcels, key=lambda p: (-p['priority'], p['deadline'], -p['value']))

def knapsack(parcels, capacity):
    """0/1 knapsack DP; returns chosen parcels, total weight, total value."""
    n = len(parcels)
    dp = [[0]*(capacity+1) for _ in range(n+1)]
    for i, p in enumerate(parcels, 1):
        w, v = p['weight'], p['value']
        for c in range(capacity+1):
            dp[i][c] = dp[i-1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i-1][c-w] + v)
    chosen, c = [], capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:
            chosen.append(parcels[i-1]); c -= parcels[i-1]['weight']
    chosen.reverse()
    return chosen, sum(p['weight'] for p in chosen), sum(p['value'] for p in chosen)

def dijkstra(graph, source):
    dist = {v: float('inf') for v in graph}; prev = {v: None for v in graph}
    dist[source] = 0; heap = [(0, source)]
    while heap:
        d, u = heappop(heap)
        if d != dist[u]: continue
        for v, w in graph[u].items():
            nd = d + w
            if nd < dist[v]: dist[v] = nd; prev[v] = u; heappush(heap, (nd, v))
    return dist, prev

def path(prev, target):
    out=[]; cur=target
    while cur is not None: out.append(cur); cur=prev[cur]
    return out[::-1]

def nearest_neighbor_tour(graph, start='Warehouse', destinations=None):
    """Greedy TSP approximation; shortest-path distances are used between nodes."""
    nodes = [n for n in graph if n != start]
    if destinations is not None:
        nodes = [n for n in destinations if n in graph and n != start]
    all_dist = {n:dijkstra(graph,n)[0] for n in graph}
    route=[start]; current=start; remaining=set(nodes); total=0
    while remaining:
        nxt=min(remaining, key=lambda n: all_dist[current][n])
        total += all_dist[current][nxt]; route.append(nxt); remaining.remove(nxt); current=nxt
    total += all_dist[current][start]; route.append(start)
    return route,total,all_dist

def run_demo():
    print('=== MINI-COURIER PLANNER ===')
    ranked=sort_parcels(PARCELS)
    print('\n1) Priority/deadline sorted parcels:')
    for p in ranked: print(f"{p['id']} -> priority {p['priority']}, deadline {p['deadline']}, weight {p['weight']}kg, value {p['value']}")
    chosen, weight, value=knapsack(ranked,CAPACITY)
    print(f'\n2) Knapsack capacity: {CAPACITY}kg | selected: {[p["id"] for p in chosen]} | weight={weight}kg | value={value}')
    print('\n3) Dijkstra shortest paths from Warehouse:')
    distances, predecessors=dijkstra(GRAPH,'Warehouse')
    for node in GRAPH:
        print(f"Warehouse -> {node}: distance {distances[node]} | path {' -> '.join(path(predecessors,node))}")
    selected_stops=sorted({p['destination'] for p in chosen})
    route, route_cost, _=nearest_neighbor_tour(GRAPH, destinations=selected_stops)
    print('\n4) Nearest-neighbor delivery route:', ' -> '.join(route))
    print('Route distance (shortest-path distances between stops):', route_cost)
    print('\n5) Delivery stops from selected parcels:', selected_stops)

if __name__=='__main__': run_demo()
