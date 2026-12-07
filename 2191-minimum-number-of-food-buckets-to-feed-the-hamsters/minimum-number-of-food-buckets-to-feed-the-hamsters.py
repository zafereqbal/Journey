class Solution(object):
    def minimumBuckets(self, hamsters):
        """
        :type hamsters: str
        :rtype: int
        """
        s = list(hamsters)
        n = len(s)
        buckets = 0
        
        for i in range(n):
            if s[i] == 'H':
                # 1. Check if already fed by a bucket on the left
                if i > 0 and s[i - 1] == 'B':
                    continue
                
                # 2. Greedily place a bucket on the right if possible
                if i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    buckets += 1
                # 3. Otherwise, place a bucket on the left if possible
                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    buckets += 1
                # 4. If neither side is empty, this hamster cannot be fed
                else:
                    return -1
                    
        return buckets
