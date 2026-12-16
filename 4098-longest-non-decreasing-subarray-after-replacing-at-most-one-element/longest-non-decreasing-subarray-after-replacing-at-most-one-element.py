class Solution(object):
    def longestSubarray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Start with the max streak without any replacement
        ans = max(left)

        for i in range(n):
            # Option 1: Extend the streak ending at i - 1 by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Option 2: Extend the streak starting at i + 1 by replacing nums[i]
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            # Option 3: Bridge left and right streaks by replacing nums[i]
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans
