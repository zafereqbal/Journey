class Solution(object):
    def replaceWords(self, dictionary, sentence):
        """
        :type dictionary: List[str]
        :type sentence: str
        :rtype: str
        """
        root_set = set(dictionary)
        words = sentence.split()
        result = []

        for word in words:
            prefix = word
            # Check prefixes from shortest (length 1) to longest
            for i in range(1, len(word) + 1):
                if word[:i] in root_set:
                    prefix = word[:i]
                    break
            result.append(prefix)

        return " ".join(result)
