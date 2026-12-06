class Solution:
    def isFascinating(self, n: int) -> bool:
        one= 2*n
        two=3*n
        res=str(n) + str(one) +str(two)
        return len(res)==9 and set(res) ==set("123456789")