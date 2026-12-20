class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        """
        we basically looking for the longest shared substr
        we can start at the shorter str
        idea 1
        store n copies on the shoter str in a set s2[:i]
        then see the longest we can get from iterating s1


        """
        # verify repetition
        if str1 + str2 != str2 + str1: return ''
        g = math.gcd(len(str1), len(str2))
        return str1[:g]