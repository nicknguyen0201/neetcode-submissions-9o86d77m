class Solution:
    def minimizeXor(self, num1: int, num2: int) -> int:
        """
        high level overview

        2 pass greedy

        first pass is to build the answer by putting 1s in the msb 1 bits num1

        second pass is to build the answer by putting remaining 1s in lowest 0 position
        
        0-29: 2^30 > 1 billion
        """
        needed = num2.bit_count()
        res = 0
        for i in range(29,-1,-1): # 29th bit down to 0th bit
            if needed and num1 & (1<<i):
                res |= 1<<i
                needed -= 1
        
        for i in range(30): #0 - 29th bit
            if needed and not num1 & (1<<i):
                res |= 1<<i
                needed -=1
        return res

