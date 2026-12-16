class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        res = []

        while columnNumber > 0:
            columnNumber -=1
            offest = columnNumber % 26
            res += chr(ord('A') + offest)
            columnNumber //=26
        return ''.join(reversed(res))    
