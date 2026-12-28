class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)
        
        # Step 1: Mark intervals covered by existing working bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1
                
        # Build a boolean array of currently illuminated positions
        lit = [False] * n
        curr = 0
        for i in range(n):
            curr += diff[i]
            if curr > 0:
                lit[i] = True
                
        # Step 2: Greedily cover remaining unlit positions
        ans = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                # Place a new bulb at i + 1 to cover [i, i + 1, i + 2]
                ans += 1
                i += 3
                
        return ans
