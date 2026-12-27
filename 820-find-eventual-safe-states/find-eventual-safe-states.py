class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
        n = len(graph)
        # 0 = unvisited, 1 = visiting (unsafe/cycle), 2 = safe
        state = [0] * n

        def is_safe(node):
            if state[node] != 0:
                return state[node] == 2
            
            state[node] = 1  # Mark as currently visiting
            for neighbor in graph[node]:
                if not is_safe(neighbor):
                    return False
            
            state[node] = 2  # All paths lead to terminal/safe nodes
            return True

        return [i for i in range(n) if is_safe(i)]
