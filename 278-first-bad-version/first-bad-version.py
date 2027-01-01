# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        """
        :type n: int
        :rtype: int
        """
        left = 1
        right = n
        
        while left < right:
            mid = left + (right - left) // 2
            
            if isBadVersion(mid):
                # mid is bad, so the first bad version is mid or to its left
                right = mid
            else:
                # mid is good, so the first bad version must be to its right
                left = mid + 1
                
        # When left == right, we have narrowed it down to the first bad version
        return left
