class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        # Assign a unique group ID to each ungrouped item (-1)
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build dependency graphs and in-degree arrays for items and groups
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1

                # Add a group dependency only if items belong to different groups
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper function for Kahn's topological sort using a standard list
        def topological_sort(graph, indegree):
            queue = [i for i in range(len(indegree)) if indegree[i] == 0]
            result = []
            head = 0

            while head < len(queue):
                node = queue[head]
                head += 1
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            return result if len(result) == len(indegree) else []

        # Sort items and groups independently
        item_order = topological_sort(item_graph, item_indegree)
        group_order = topological_sort(group_graph, group_indegree)

        if not item_order or not group_order:
            return []

        # Bucket the sorted items into their respective groups
        items_by_group = [[] for _ in range(m)]
        for item in item_order:
            items_by_group[group[item]].append(item)

        # Combine items following the valid group order
        ans = []
        for grp in group_order:
            ans.extend(items_by_group[grp])

        return ans
