class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        chars = list(s)

        for i in range(1, len(chars), 2):
            shifted_char = chr(ord(chars[i - 1]) + int(chars[i]))
            chars[i] = shifted_char

        return "".join(chars)