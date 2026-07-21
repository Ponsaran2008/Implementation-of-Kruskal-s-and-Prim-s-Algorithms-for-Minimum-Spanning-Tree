import heapq

# Union-Find (Disjoint Set)
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        root_x = self.find(x)
        root_y = self.find(y)

        if root_x == root_y:
            return False

        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1

        return True


# Kruskal's Algorithm
def kruskal(n, edges):
    edges = sorted(edges)

    uf = UnionFind(n)
    mst = []
    total_cost = 0

    for weight, u, v in edges:
        if uf.union(u, v):
            mst.append((u, v, weight))
            total_cost += weight

        if len(mst) == n - 1:
            break

    return mst, total_cost


# Prim's Algorithm
def prim(n, graph, start=0):
    visited = [False] * n
    priority_queue = [(0, start, -1)]
    mst = []
    total_cost = 0

    while priority_queue:
        weight, node, parent = heapq.heappop(priority_queue)

        if visited[node]:
            continue

        visited[node] = True
        total_cost += weight

        if parent != -1:
            mst.append((parent, node, weight))

        for neighbour, edge_weight in graph.get(node, []):
            if not visited[neighbour]:
                heapq.heappush(priority_queue, (edge_weight, neighbour, node))

    return mst, total_cost


# Main Program
n = 7

edges = [
    (7, 0, 1),
    (5, 0, 3),
    (8, 1, 2),
    (9, 1, 3),
    (7, 1, 4),
    (5, 2, 4),
    (15, 3, 4),
    (6, 3, 5),
    (8, 4, 5),
    (9, 4, 6),
    (11, 5, 6)
]

graph = {}

for weight, u, v in edges:
    graph.setdefault(u, []).append((v, weight))
    graph.setdefault(v, []).append((u, weight))

kruskal_mst, kruskal_cost = kruskal(n, edges)
prim_mst, prim_cost = prim(n, graph)

print("Kruskal's Minimum Spanning Tree")
for u, v, weight in kruskal_mst:
    print(f"{u} - {v} : {weight}")
print("Total Cost =", kruskal_cost)

print()

print("Prim's Minimum Spanning Tree")
for u, v, weight in prim_mst:
    print(f"{u} - {v} : {weight}")
print("Total Cost =", prim_cost)
