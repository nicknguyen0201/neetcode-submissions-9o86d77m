class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        """
        this is really similar to hexadecimal
        we have a-z instead of a - f
        and when af we do 26*1+6 instead of 16
        """
        res=[]
        while columnNumber >0: #25
            columnNumber -= 1
            offset = columnNumber % 26 
            res.append(chr(offset + ord('A')))
            columnNumber //= 26
      
        return ''.join(reversed(res))