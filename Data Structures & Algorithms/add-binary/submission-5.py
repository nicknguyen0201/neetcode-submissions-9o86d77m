class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j = len(a) - 1, len(b) - 1
        carry=0
        res = []
        while i>=0 or j>=0 or carry:
            a_bit = 0 if i < 0 else int(a[i])
            b_bit = 0 if j < 0 else int(b[j])

            #sum
            partial_sum = a_bit ^ b_bit
            final_sum  = partial_sum ^ carry
            res.append(str(final_sum))
            new_carry = (a_bit & b_bit) | (partial_sum & carry)
            carry = new_carry

            i-=1
            j-=1
        
        return ''.join(reversed(res))