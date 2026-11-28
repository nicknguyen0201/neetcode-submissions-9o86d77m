class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        """
        town judge has no outgoing edge (trust no one)
        everyone has an outgoing edge to town judge 
        town judge is a sink in the grpah

        idea 1:
        adj list of outgoing eges to people you trust
        the only node with no outgoing edges is town judge candidates
        

        idea 2: additoion to idea 1 we another map to track how many people trusting me 

        when find town judge the people who trust no one in idea one and the person who everyone trust in idea 2 is the town judge

        also track of villager count

        town judge candidates are people who trust no one and everyone trust the person
        """
        trusted_by = defaultdict(int)
        adj_list = defaultdict(list)
      
        
        for u, v in trust:
            adj_list[u].append(v)
            trusted_by[v] += 1 

        #find town judge candidate
        
        town_judge_candidates = [ person for person, cnt in trusted_by.items() if cnt == n-1 ]
        for candidate in town_judge_candidates:
            if len(adj_list[candidate]) == 0:
                return candidate
        return -1 
