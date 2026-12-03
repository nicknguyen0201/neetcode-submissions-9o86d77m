class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        """
            high level overview
             abc
             bcd
            [ 11]
             2

            plan
            idea 1
            what if we keep a sliding widow expanding whenever we can add a word to our window, if at somepoint we can't anymore, remove the leftmost element and free up maxCost. Additionally keep a updating max result seen

            we need a func to calc cost
            psudo code
            def cost_calc(a: char, b: char)-> int:
                return abs(ord(a)-ord(b))
            left, right = 0,0
            longest_substr = 0
            for right in range:
                while cost is not enough
                    move left
                    add cost back to maxCost
                     # edecase is left=right,
                    if left > right
                        break
                subtract from cost
                longest_substr = max(longest_substr, left-right +1)
        """
        def cost_calc(a: char, b: char)-> int:
                return abs(ord(a)-ord(b))
        #maxCost=1
        n = len(s)
        left = 0#1
        longest_substr = 0 #1
        for right in range(n): #2
            curr_char_cost = cost_calc(s[right],t[right]) #1
            while left < n and maxCost < curr_char_cost:#can't afford
                if left >= right:
                    break
                recovered_cost = cost_calc(s[left],t[left])#0
                maxCost += recovered_cost
                left += 1 #1
                
            #can afford?
            if maxCost >= curr_char_cost: #0>=1
                maxCost -= curr_char_cost
                longest_substr = max(longest_substr, right - left +1)
            else: #there will be an interval gap,reset left and right to same starting
                left = right + 1

        return longest_substr
