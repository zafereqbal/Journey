class Solution(object):
    def validArrangement(self, pairs):
        """
        :type pairs: List[List[int]]
        :rtype: List[List[int]]
        """
        adj = {}
        out_deg = {}
        in_deg = {}
        
        # Build adjacency list and track in/out degrees
        for u, v in pairs:
            if u not in adj:
                adj[u] = []
            adj[u].append(v)
            out_deg[u] = out_deg.get(u, 0) + 1
            in_deg[v] = in_deg.get(v, 0) + 1
            
        # Find the starting node (out-degree is 1 greater than in-degree)
        start = pairs[0][0]
        for node in out_deg:
            if out_deg[node] - in_deg.get(node, 0) == 1:
                start = node
                break
                
        # Iterative Hierholzer's algorithm using a list as a stack
        stack = [start]
        path = []
        
        while stack:
            curr = stack[-1]
            if curr in adj and adj[curr]:
                stack.append(adj[curr].pop())
            else:
                path.append(stack.pop())
                
        # Reverse the nodes and reconstruct the pairs
        path.reverse()
        res = []
        for i in range(len(path) - 1):
            res.append([path[i], path[i + 1]])
            
        return res
