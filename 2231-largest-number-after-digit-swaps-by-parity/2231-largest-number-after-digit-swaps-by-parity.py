
class Solution:
    def largestInteger(self, num: int) -> int:
        digits = list(str(num))

        even = []
        odd = []

        for digit in digits:
            if int(digit) % 2 == 0:
                even.append(digit)
            else:
                odd.append(digit)

        even.sort(reverse=True)
        odd.sort(reverse=True)

        even1 = 0
        odd1= 0
        res = []

        for digit in digits:
            if int(digit) % 2 == 0:
                res.append(even[even1])
                even1 += 1
            else:
                res.append(odd[odd1])
                odd1 += 1

        return int("".join(res))
