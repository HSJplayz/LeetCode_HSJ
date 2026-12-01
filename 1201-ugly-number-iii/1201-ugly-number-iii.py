import math
class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return (x * y) // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)
        abc = lcm(ab, c)

        def count(num):
            return (num // a + num // b + num // c 
                    - num // ab - num // bc - num // ac 
                    + num // abc)

        low = 1
        high = 2 * 10**9
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if count(mid) >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans