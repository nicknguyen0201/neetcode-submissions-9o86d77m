class Solution:
    def romanToInt(self, s: str) -> int:
        """
        check 3 cases I, X, C if it follow by V, L, D subtract and add to sum
        """
        roman = {'I':1,
                'V':5,
                'X':10,
                'L':50,
                'C':100,
                'D':500,
                'M':1000}
        res = 0
        i = 0
        while i < len(s):
            if i+1 < len(s) and s[i] == 'I' and (s[i+1] == 'V' or s[i+1] =='X'):
                res += roman[s[i+1]] - roman[s[i]]
                i += 2
            elif i+1 < len(s) and s[i] == 'X' and (s[i+1] == 'L' or s[i+1] =='C'):
                res += roman[s[i+1]] - roman[s[i]]
                i += 2
            elif i+1 < len(s) and s[i] == 'C' and (s[i+1] == 'D' or s[i+1] =='M'):
                res += roman[s[i+1]] - roman[s[i]]
                i += 2
            else:
                res += roman[s[i]]
                i += 1
        return res

