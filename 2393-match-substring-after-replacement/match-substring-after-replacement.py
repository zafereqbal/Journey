class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        # Map each old character to a set of allowed new characters
        allowed = {}
        for old_char, new_char in mappings:
            if old_char not in allowed:
                allowed[old_char] = set()
            allowed[old_char].add(new_char)
        
        n = len(s)
        m = len(sub)
        
        # Check every possible starting position of sub in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                
                # Valid if characters already match OR if sub_char can be mapped to s_char
                if s_char != sub_char and (sub_char not in allowed or s_char not in allowed[sub_char]):
                    match = False
                    break
            
            if match:
                return True
                
        return False
