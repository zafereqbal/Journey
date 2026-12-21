class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n1, n2 = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            if (i, j, diff) in memo:
                return memo[(i, j, diff)]

            # Base case: reached the end of both strings
            if i == n1 and j == n2:
                return diff == 0

            # Case 1: s1[i] is a digit -> try all possible consecutive number groupings
            if i < n1 and s1[i].isdigit():
                val = 0
                for k in range(i, n1):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[(i, j, diff)] = True
                        return True
                memo[(i, j, diff)] = False
                return False

            # Case 2: s2[j] is a digit -> try all possible consecutive number groupings
            if j < n2 and s2[j].isdigit():
                val = 0
                for k in range(j, n2):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[(i, j, diff)] = True
                        return True
                memo[(i, j, diff)] = False
                return False

            # Case 3: s1 has extra wildcard characters to cover s2[j]
            if diff > 0 and j < n2:
                res = dfs(i, j + 1, diff - 1)
                memo[(i, j, diff)] = res
                return res

            # Case 4: s2 has extra wildcard characters to cover s1[i]
            if diff < 0 and i < n1:
                res = dfs(i + 1, j, diff + 1)
                memo[(i, j, diff)] = res
                return res

            # Case 5: diff == 0 and both characters are lowercase letters
            if diff == 0 and i < n1 and j < n2 and s1[i] == s2[j]:
                res = dfs(i + 1, j + 1, 0)
                memo[(i, j, diff)] = res
                return res

            memo[(i, j, diff)] = False
            return False

        return dfs(0, 0, 0)
