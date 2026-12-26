class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        # Track the state of bulbs 1 through 100 (all initially False / off)
        is_on = [False] * 101
        
        # Flip the state for every toggle in the input list
        for b in bulbs:
            is_on[b] = not is_on[b]
            
        # Collect bulbs that remain on in ascending order
        return [i for i in range(1, 101) if is_on[i]]
