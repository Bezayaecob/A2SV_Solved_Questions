class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        total = 0

        for i in range(len(s)):
            position = t.index(s[i])
            total += abs(i - position)

        return total