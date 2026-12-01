import math

class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def gcd(x, y):
            while y:
                x, y = y, x % y
            return x

        def lcm(x, y):
            return (x * y) // gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(a, bc)

        def count(num):
            return (num // a + num // b + num // c 
                    - num // ab - num // bc - num // ac 
                    + num // abc)

        left, right = 1, 2 * 10**9
        while left < right:
            mid = left + (right - left) // 2
            if count(mid) < n:
                left = mid + 1
            else:
                right = mid
                
        return left
