class Solution(object):
    def combine(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: List[List[int]]
        """
        result = []
        
        def backtrack(start, current):
            # Base case: combination has reached required size k
            if len(current) == k:
                result.append(list(current))
                return
            
            # Pruning: calculate how many numbers we still need
            need = k - len(current)
            # We only need to iterate up to n - need + 1
            for i in range(start, n - need + 2):
                current.append(i)
                backtrack(i + 1, current)
                current.pop() # Backtrack to try the next number
                
        backtrack(1, [])
        return result
