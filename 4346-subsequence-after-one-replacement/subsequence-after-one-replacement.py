class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i]: earliest index in t where s[:i] finishes matching
        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i + 1] = j
                j += 1
            else:
                break

        # If s is already a subsequence without any replacement
        if pref[n] < m:
            return True

        # suff[i]: latest index in t where s[i:] starts matching
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # Try replacing s[i] with a wildcard character
        for i in range(n):
            if pref[i] != m and suff[i + 1] != -1:
                # Check if at least 1 character exists in t between pref[i] and suff[i + 1]
                if pref[i] + 1 < suff[i + 1]:
                    return True

        return False
