class Solution:
    def lengthOfLongestSubstringKDistinct(self, s: str, k: int) -> int:
        """
        overview 
        this ask for keeping track of a unique char count so it never exceed k

        plan

        have a freq map char - count
        sliding window l,r
        when a new char come in, record it in freq map, and increase count in freq
        if unique count ever exceed k, increase l
        

        """
        freq = defaultdict(int)
        l = 0
        res = 0
        for r in range(len(s)):
            freq[s[r]] += 1
       
            while len(freq) > k:
                freq[s[l]] -= 1
                if freq[s[l]] == 0:
                    del freq[s[l]]
                l += 1
            res = max(res, r - l + 1)
        return res
                