class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        # 1. Count occurrences of each string
        counts = {}
        for s in arr:
            counts[s] = counts.get(s, 0) + 1
            
        # 2. Iterate in original order to find the kth distinct string
        for s in arr:
            if counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        # 3. Return empty string if fewer than k distinct strings exist
        return ""
