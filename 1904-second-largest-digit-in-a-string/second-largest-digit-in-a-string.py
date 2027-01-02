class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = -1
        second = -1
        
        for char in s:
            if char.isdigit():
                num = int(char)
                if num > first:
                    second = first
                    first = num
                elif second < num < first:
                    second = num
                    
        return second
