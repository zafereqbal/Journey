class Solution(object):
    def findTheCity(self, n, edges, distanceThreshold):
        """
        :type n: int
        :type edges: List[List[int]]
        :type distanceThreshold: int
        :rtype: int
        """
        # 1. Initialize distance matrix with infinity
        dist = [[float('inf')] * n for _ in range(n)]
        for i in range(n):
            dist[i][i] = 0
            
        # 2. Fill in initial bidirectional edge weights
        for u, v, w in edges:
            dist[u][v] = w
            dist[v][u] = w
            
        # 3. Floyd-Warshall algorithm for all-pairs shortest paths
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]
                        
        # 4. Find the city with the fewest reachable neighbors
        min_count = n
        result_city = -1
        
        for i in range(n):
            reachable_count = 0
            for j in range(n):
                if i != j and dist[i][j] <= distanceThreshold:
                    reachable_count += 1
            
            # Use '<=' to automatically favor the larger city index on ties
            if reachable_count <= min_count:
                min_count = reachable_count
                result_city = i
                
        return result_city
