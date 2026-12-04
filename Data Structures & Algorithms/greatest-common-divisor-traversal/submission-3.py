class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        """
        overview
        gcd(4,12) = 4

        verify each gcd might take O(N) as we need to go from 2 to min(4,12)

        nested for loop to check every valid pair
        return if false

        MISSED: 2 indices can have no gcd, but still connected b/c they have an intermediary index both can reach

        Viewed solution:
        overview
        we can use gdc function from math lib
        we model this as a graph problem

        each index = node if have gcd with another index, edge between 2 nodes
        then the graph will become 1 big connected component, if anynode got single out we can do 1 pass dfs on the connected component and whatever we don't get to is return false

        """
        n = len(nums)
        adj_list = defaultdict(list)
        visited = [False] * n
        for i in range(n):
            for j in range(i+1,n):
                if math.gcd(nums[i],nums[j]) > 1:
                    adj_list[i].append(j)
                    adj_list[j].append(i)
        def dfs(start,visited):
            visited[start] = True
            for neighbor in adj_list[start]:
                if visited[neighbor] == False:
                    dfs(neighbor,visited)
        dfs(0,visited)
        for node in visited:
            if not node:
                return False
        return True

