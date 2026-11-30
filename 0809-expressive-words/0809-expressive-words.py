
class Solution:
    def expressiveWords(self, s: str, words: List[str]) -> int:
        count = 0

        for word in words:
            i = 0
            j = 0
            valid = True

            while i < len(s) and j < len(word):
                if s[i] != word[j]:
                    valid = False
                    break

                sStart = i
                wordStart = j

                while i < len(s) and s[i] == s[sStart]:
                    i += 1

                while j < len(word) and word[j] == word[wordStart]:
                    j += 1

                sCount = i - sStart
                wordCount = j - wordStart

                if sCount < wordCount:
                    valid = False
                    break

                if sCount < 3 and sCount != wordCount:
                    valid = False
                    break

            if i != len(s) or j != len(word):
                valid = False

            if valid:
                count += 1

        return count
