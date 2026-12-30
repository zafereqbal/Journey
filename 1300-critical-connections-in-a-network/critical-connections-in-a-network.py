class Solution(object):
    def criticalConnections(self, n, connections):
        """
        :type n: int
        :type connections: List[List[int]]
        :rtype: List[List[int]]
        """
        graph = [[] for _ in range(n)]
        for u, v in connections:
            graph[u].append(v)
            graph[v].append(u)

        disc = [-1] * n
        low = [-1] * n
        parent = [-1] * n
        idx = [0] * n
        bridges = []

        disc[0] = low[0] = 0
        timer = 1
        stack = [0]

        while stack:
            u = stack[-1]
            if idx[u] < len(graph[u]):
                v = graph[u][idx[u]]
                idx[u] += 1

                if v == parent[u]:
                    continue

                if disc[v] == -1:
                    parent[v] = u
                    disc[v] = low[v] = timer
                    timer += 1
                    stack.append(v)
                else:
                    if disc[v] < low[u]:
                        low[u] = disc[v]
            else:
                stack.pop()
                p = parent[u]
                if p != -1:
                    if low[u] < low[p]:
                        low[p] = low[u]
                    if low[u] > disc[p]:
                        bridges.append([p, u])

        return bridges
