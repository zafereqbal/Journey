class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        limit = 10**5

        max_pair_abs = max(
            abs(nums[-1] * nums[-2]),
            abs(nums[-0] * nums[1]),
            abs(nums[0] * nums[-1]),
        )
        return max_pair_abs * limit