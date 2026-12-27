class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        """
        Maintani a size k window
        inside the window we keep track of the largest repeating char
        have a counter to keep track of char
        Input: s = "AAABA BB", k = 1
        maxf=4
        max_len=4

        """
        """
        12/18/2026
        k=2
        mp{A:3
        B:3 }
        current window size = 6
        max window size = 6
        A A B B B B A A C C C A A
            l.        r
        window size = maxf + k
        maxf = 

        """
        max_char = 'A'
        left = 0
        freq = defaultdict(int)
        res = 0
        for right, c in enumerate(s):
            freq[c] += 1
            if freq[c] > freq[max_char]:
                max_char = c
            if right - left + 1 > freq[max_char] + k:
                freq[s[left]] -= 1
                left += 1
            res = max(res, right - left + 1)
        return res
       


