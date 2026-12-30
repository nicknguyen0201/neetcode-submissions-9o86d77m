class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        
        """
        [ [1,3,2], [5,6,4], [8,10,1]]
        k = 4
        j= 1
        res = 6
        window = 
        for i in range( 3)
            end = 1 + 4 -1 = 4
            while 1< 3 and 6 < 4
                window += 3-1+1 *2 = 6
                j+=1
            partial = 0
            if j < 3 and 5 <= 4
            res =max(res, wind+partial)

            if 1 > 0:
                l,r,c = 1,3,2
                window -= 6
        """
        def sliding(segments:List[List[int]])->int:
            j = 0
            res = 0
            n = len(segments)
            segments.sort()
            window = 0
            for i in range(n):
                l, r, c = segments[i]
                end = l + k -1
             
                while j < n and segments[j][1] <= end:
                    window += (segments[j][1] - segments[j][0] + 1) * segments[j][2]
                    j += 1
                partial = 0
                if j < n and segments[j][0] <= end:
                    partial += (end - segments[j][0]+1) * segments[j][2]
                res = max(res, window + partial)
                if j > i:# prepare for i to move forward
                    window -= (r-l+1) *c
                else: 
                    j += 1
            return res
            
        backward = [[-r, -l, c] for l, r, c in coins]
        return max(sliding(coins), sliding(backward))


