class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merge_len = min(len(word1),len(word2))
        res = []
        for i in range(merge_len):
            res.append(word1[i])
            res.append(word2[i])
        if len(word1) == len(word2):
            pass
        elif len(word1) < len(word2):
            res.append(word2[merge_len:])
        else:
            res.append(word1[merge_len:])
        return ''.join(res)