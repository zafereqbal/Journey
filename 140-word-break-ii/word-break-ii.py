class Solution(object):
    def wordBreak(self, s, wordDict):
        """
        :type s: str
        :type wordDict: List[str]
        :rtype: List[str]
        """
        word_set = set(wordDict)
        memo = {}

        def backtrack(start):
            # Return cached result if already computed
            if start in memo:
                return memo[start]
            
            # Base case: reached the end of the string
            if start == len(s):
                return [""]
            
            res = []
            # Try every possible end index for the current prefix
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in word_set:
                    # Get all valid sentences for the remaining substring
                    sub_sentences = backtrack(end)
                    for sub in sub_sentences:
                        if sub:
                            res.append(word + " " + sub)
                        else:
                            res.append(word)
                            
            memo[start] = res
            return res

        return backtrack(0)
