
import string

class Solution:
    def mostCommonWord(self, paragraph: str, banned: List[str]) -> str:
        paragraph = paragraph.lower()

        for char in string.punctuation:
            paragraph = paragraph.replace(char, " ")

        words = paragraph.split()

        bannedSet = set(banned)
        wordCount = {}

        for word in words:
            if word not in bannedSet:
                wordCount[word] = wordCount.get(word, 0) + 1

        return max(wordCount, key=wordCount.get)
