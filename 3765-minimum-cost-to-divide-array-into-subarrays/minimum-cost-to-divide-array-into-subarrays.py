class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # 1. Build 1-indexed prefix sums for nums and cost
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
            
        # 2. Initialize DP array
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        # 3. Compute minimum cost for each prefix length j
        for j in range(1, n + 1):
            for i in range(j):
                subarray_base = pn[j] * (pc[j] - pc[i])
                future_k_penalty = k * (pc[n] - pc[i])
                dp[j] = min(dp[j], dp[i] + subarray_base + future_k_penalty)
                
        return dp[n]
