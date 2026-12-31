class Solution:
    def maximumAnd(self, capacities: List[int], budget: int, k: int) -> int:
        """
        capacities =   [5,2,8,6], budget = 4, k = 3
                cost = [0,2,4,0]
        ans = 0

        for shift in range (30,-1,-1): 30
            bit = 1 << 0 = 1 #0001 0101
            trial = [0,3,5,1]
            for x= 5, spent=0 in zip capacity, cost
                if spent: 0

                else:
                    trial.append()
            if sum([0,0,2]) <= 4:
                cost = trial
                answer |= bit

        """













        res = 0
        cost  = [0]*len(capacities)
        for shift in range(30, -1, -1):
            bit = 1 << shift
            raising_cost_trials = []
            for capacity, spent in zip(capacities, cost):
                if spent != 0:
                    #capacity already rounded to 0, so just add bit
                    raising_cost_trials.append(spent + bit)
                else:
                    #cost for capacity to match bit
                    raising_cost_trials.append(0 if bit & capacity != 0 else bit - capacity%bit)
            if sum(sorted(raising_cost_trials)[:k]) <= budget:
                cost = raising_cost_trials
                res |= bit
        return res

