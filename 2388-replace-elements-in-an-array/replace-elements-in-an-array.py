class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """
        # Step 1: Store the initial index of every number
        pos = {num: i for i, num in enumerate(nums)}
        
        # Step 2: Apply each replacement operation in O(1) time
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            
            # Update the index mapping
            pos[new_val] = idx
            del pos[old_val]
            
        return nums
