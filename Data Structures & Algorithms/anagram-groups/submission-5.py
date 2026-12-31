class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        highlevel overviewq
        output list of buckets of similar words

        plan:
        how to know 2 words has same, compare freq hash maps

        build adj list key by the hashmap freqency
        """
        adj_list = defaultdict(list)
        for word in strs:
            freq_hash = [0]*26
            for c in word:
                freq_hash[ord(c)-ord('a')] += 1
            #insert
            key = ''.join(str(freq_hash))
            adj_list[key].append(word)
        res = [lst for _,lst in adj_list.items()]
        return res