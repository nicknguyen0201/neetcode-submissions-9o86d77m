class Solution:
    def isAlienSorted(self, words: List[str], order: str) -> bool:

        """
        highlevel overview
        sorted list
        compare 2 words next to each other
        find the first difference
        if the prev word diff char is smaller than the next word, then move on, otherwise false

        check if valid order given 2 char (prev, next)
        get index of char from order
        return true if prev idx < next idx

        pseudo code
        def is_valid(w1, w2):
            w1_len=len(w1)
            w2_len=len(w2)

            for i in range(min(w1_len,w2_len)):
                if w1[i] == w2[i]:
                    continue
                w1_idx = order.indexof(w1[i])
                w2_idx = order.indexof(w2[i])
                if w1_idx > w2_idx:
                    return False
            return True

        for i in range(1,n) 
            prev_word = words[i-1]
            next_word = words[i]

            if not is_valid(prev_word,next_word):
                return False
            

        """
        def is_valid(w1, w2):
            w1_len=len(w1)
            w2_len=len(w2)

            for i in range(min(w1_len,w2_len)):
                if w1[i] == w2[i]:
                    continue
                w1_idx = order.index(w1[i])
                w2_idx = order.index(w2[i])
                if w1_idx > w2_idx:
                    return False
                break
            if w1[:min(w1_len,w2_len)] == w2[:min(w1_len,w2_len)] and len(w1) > len(w2):
                return False
            return True
        n = len(words)
        for i in range(1,n):
            prev_word = words[i-1]
            next_word = words[i]

            if not is_valid(prev_word,next_word):
                return False
        return True
        