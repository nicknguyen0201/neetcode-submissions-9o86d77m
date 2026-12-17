class Solution:
    def tribonacci(self, n: int) -> int:
        
        if n == 0: return 0
        if n == 1 or n == 2: return 1
        tn0 = 0
        tn1 = 1
        tn2 = 1
        for i in range(2,n):
            tn3 = tn0 + tn1 + tn2
            tn0 = tn1
            tn1 = tn2
            tn2 = tn3
        return tn2
