class Solution(object):
    def sumSubarrayMins(self, arr):
        """
        :type arr: List[int]
        :rtype: int
        """
        MOD = 10**9 + 7
        n = len(arr)
        
        left = [0] * n
        right = [0] * n
        stack = []
        
        # 1. Distance to Previous Less Element (strictly less)
        for i in range(n):
            while stack and arr[stack[-1]] > arr[i]:
                stack.pop()
            left[i] = i - stack[-1] if stack else i + 1
            stack.append(i)
            
        stack = []
        
        # 2. Distance to Next Less or Equal Element (less or equal)
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            right[i] = stack[-1] - i if stack else n - i
            stack.append(i)
            
        # 3. Calculate total sum of contributions
        total_sum = 0
        for i in range(n):
            total_sum = (total_sum + arr[i] * left[i] * right[i]) % MOD
            
        return total_sum
