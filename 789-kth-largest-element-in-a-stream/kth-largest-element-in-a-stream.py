class KthLargest(object):

    def __init__(self, k, nums):
        """
        :type k: int
        :type nums: List[int]
        """
        self.k = k
        # Sort the initial numbers and keep only the k largest in ascending order
        self.stream = sorted(nums)[-k:]

    def add(self, val):
        """
        :type val: int
        :rtype: int
        """
        # Use binary search to find the insertion index for val
        left, right = 0, len(self.stream)
        while left < right:
            mid = (left + right) // 2
            if self.stream[mid] < val:
                left = mid + 1
            else:
                right = mid

        # Insert val in sorted order
        self.stream.insert(left, val)

        # If we have more than k elements, remove the smallest one
        if len(self.stream) > self.k:
            self.stream.pop(0)

        # The first element in the top-k sorted list is the kth largest
        return self.stream[0]
