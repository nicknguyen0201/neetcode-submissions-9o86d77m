class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        """
        high level
        sorted, with potentially more than 1 duplicate
        rule out binary search

        modify array inplace. and return k
        suggests some sort of swapping
        
        since array in non decreasing 
        Plan:
        keep a left pointer at index 0, track non dup, non decresing element

        right pointer will compare the current element with the element left ptr is at, and if it's dup, move right
        if not dup, move left and put new element in the new pos
        [1,2,3,3,4]
             l,  r
        """
        l = 0
        for r in range(len(nums)):
            if l == r:
                continue
            if nums[l] == nums[r]:
                continue
            if nums[l] != nums[r]:
                l +=1
                nums[l] = nums[r]


        return l + 1