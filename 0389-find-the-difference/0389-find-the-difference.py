
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        count = {}

        for char in s:
            count[char] = count.get(char, 0) + 1

        for char in t:
            if char in count and count[char] > 0:
                count[char] -= 1
            else:
                return char
