class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()
        # stop at 1 or when numbers start repeating
        while n != 1 and n not in seen:
            seen.add(n)
            total = 0
            while n:
                total += (n % 10) ** 2
                n //= 10
            n = total
        return n == 1
