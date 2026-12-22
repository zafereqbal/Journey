class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # Count character frequencies using a dictionary
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
            
        # If distinct characters are already <= k, no deletions needed
        if len(freq) <= k:
            return 0
            
        # Sort frequencies in ascending order and sum the smallest ones to remove
        counts = sorted(freq.values())
        excess_distinct = len(counts) - k
        
        return sum(counts[:excess_distinct])
