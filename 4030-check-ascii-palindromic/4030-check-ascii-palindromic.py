class Solution:
    def isPalindromic(self, s: str) -> bool:
        binary=""
        for char in s:
            binary+= bin(ord(char))[2:].zfill(8)
        return binary==binary[::-1]

    
        
        