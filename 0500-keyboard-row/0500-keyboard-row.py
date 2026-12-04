class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        row1 = "qwertyuiop"
        row2 = "asdfghjkl"
        row3 = "zxcvbnm"
        res=[]
        for word in words:
            low=word.lower()
            if low[0] in row1:
                row=row1
            elif low[0] in row2:
                row=row2
            else:
                row=row3
            vaild= True
            for char in low:
                if char not in row:
                    vaild= False 
                    break
            if vaild:
                res.append(word)
        return res
            
        