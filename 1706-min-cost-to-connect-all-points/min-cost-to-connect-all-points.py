class Solution(object):
    def minCostConnectPoints(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        n = len(points)
        visited = [False] * n
        min_dist = [float('inf')] * n
        min_dist[0] = 0
        total_cost = 0
        
        for _ in range(n):
            # Find the unvisited node with the smallest connection cost
            curr_node = -1
            for i in range(n):
                if not visited[i] and (curr_node == -1 or min_dist[i] < min_dist[curr_node]):
                    curr_node = i
            
            # Add node to MST
            visited[curr_node] = True
            total_cost += min_dist[curr_node]
            
            # Update distances to remaining unvisited nodes
            x1, y1 = points[curr_node]
            for next_node in range(n):
                if not visited[next_node]:
                    x2, y2 = points[next_node]
                    dist = abs(x1 - x2) + abs(y1 - y2)
                    if dist < min_dist[next_node]:
                        min_dist[next_node] = dist
                        
        return total_cost
