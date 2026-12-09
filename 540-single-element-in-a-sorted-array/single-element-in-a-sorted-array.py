class Solution(object):
    def singleNonDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        left = 0
        right = len(nums) - 1
        
        while left < right:
            mid = left + (right - left) // 2
            
            # Ensure mid is even so we always compare the first element of a potential pair
            if mid % 2 == 1:
                mid -= 1
                
            # If the pair is intact, the single element is in the right half
            if nums[mid] == nums[mid + 1]:
                left = mid + 2
            # Otherwise, the single element is at mid or in the left half
            else:
                right = mid
                
        return nums[left]
