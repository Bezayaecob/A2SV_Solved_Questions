
import math

class Solution:
    def checkDivisibility(self, n: int) -> bool:
        digits = [int(digit) for digit in str(n)]

        one = sum(digits)
        two = math.prod(digits)

        res = one + two

        return n % res == 0

        