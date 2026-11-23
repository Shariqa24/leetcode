class DSU:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def find(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1


class Solution:
    def removeStones(self, stones: list[list[int]]) -> int:
        dsu = DSU()
        offset = 10001
        active_nodes = set()

        for r, c in stones:
            row_node = r
            col_node = c + offset
            dsu.union(row_node, col_node)
            active_nodes.add(row_node)
            active_nodes.add(col_node)

        components = sum(1 for node in active_nodes if dsu.find(node) == node)
        return len(stones) - components
