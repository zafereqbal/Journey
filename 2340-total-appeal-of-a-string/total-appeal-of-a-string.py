class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last_seen = {}
        total_appeal = 0
        n = len(s)
        
        for i, char in enumerate(s):
            prev = last_seen.get(char, -1)
            total_appeal += (i - prev) * (n - i)
            last_seen[char] = i
            
        return total_appeal
