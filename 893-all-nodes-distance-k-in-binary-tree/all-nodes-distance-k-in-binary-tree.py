class Solution(object):
    def distanceK(self, root, target, k):
        """
        :type root: TreeNode
        :type target: TreeNode
        :type k: int
        :rtype: List[int]
        """
        # Step 1: Map each node to its parent using DFS
        parent_map = {}

        def dfs(node, parent):
            if not node:
                return
            parent_map[node] = parent
            dfs(node.left, node)
            dfs(node.right, node)

        dfs(root, None)

        # Step 2: Perform BFS starting from the target node
        queue = [(target, 0)]  # (current_node, current_distance)
        visited = set([target])
        result = []
        head = 0  # Pointer to simulate O(1) popleft without collections.deque

        while head < len(queue):
            curr, dist = queue[head]
            head += 1

            # If we reached distance k, collect the node's value
            if dist == k:
                result.append(curr.val)
                continue  # No need to explore further beyond distance k

            # Explore all 3 possible neighbors: left child, right child, and parent
            for neighbor in (curr.left, curr.right, parent_map[curr]):
                if neighbor and neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, dist + 1))

        return result
