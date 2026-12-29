class Solution:
    def lengthOfLongestSubstringTwoDistinct(self, s: str) -> int:
        """
        overview 
        longest substr, but freq each char < 2

        plans:
        slidih window
        idea1:
        unique_chars stores unique chars in the substring
        freq map to store char and freq
        l,r pointer
        freq map update unique_char when a never seen before char comes in
        if unique_char past 2, move left
        take max every iteration

        pseudo code
        for r in range n

            if freq of sr ==0:
                unique +1
            freq sr +=1
            while unique >2:
                move left
                update freq
                if some char == 0 
                    subtract unique
            res = max(res, window)

        dry run 
        c   c   a   a   b   b   b
                l               r
        freq ={ c: 0
                a: 2
                b: 1}
        unique = 2
        res = 4

        """
        res = 0
        n = len(s)
        unique = 0
        freq = defaultdict(int)
        l = 0
        for r in range(n):

            if freq[s[r]] ==0:
                unique += 1
            freq[s[r]] +=1
            while unique > 2:
                freq[s[l]] -= 1
                if freq[s[l]] == 0: 
                    unique -= 1
                l += 1
            res = max(res, r - l + 1)

        return res