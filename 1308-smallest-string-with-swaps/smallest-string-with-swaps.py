class Solution(object):
    def smallestStringWithSwaps(self, s, pairs):
        """
        :type s: str
        :type pairs: List[List[int]]
        :rtype: str
        """
        n = len(s)
        parent = list(range(n))

        # Find with path compression
        def find(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        # Union connected indices
        for u, v in pairs:
            root_u = find(u)
            root_v = find(v)
            if root_u != root_v:
                parent[root_u] = root_v

        # Group indices and characters by their connected component
        groups_idx = {}
        groups_char = {}
        for i in range(n):
            root = find(i)
            if root not in groups_idx:
                groups_idx[root] = []
                groups_char[root] = []
            groups_idx[root].append(i)
            groups_char[root].append(s[i])

        # Sort characters within each component and place them back
        res = [''] * n
        for root in groups_idx:
            indices = groups_idx[root]
            chars = sorted(groups_char[root])
            for idx, char in zip(indices, chars):
                res[idx] = char

        return "".join(res)
