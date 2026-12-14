class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.

        idea 1
        swap everything in nums1 that is larger than the last number of num2 to the end first to make space

        fill in last number in nums2
        repeat

        pseudo code
        [10, 20,  10,  20, 20,40], [1,  2]
    idx1      f                        idx2
        """
        idx_nums1, free_slot = m-1, len(nums1)-1
        idx_nums2 = n-1
        while idx_nums1 >=0 or idx_nums2 >=0:
           
            if idx_nums1 < 0:
                nums1[free_slot] = nums2[idx_nums2]
                idx_nums2 -= 1
            elif idx_nums2 < 0:
                nums1[free_slot] = nums1[idx_nums1]
                idx_nums1 -= 1
            elif nums1[idx_nums1] > nums2[idx_nums2]:
                nums1[free_slot] = nums1[idx_nums1]
                idx_nums1 -= 1
            else:
                nums1[free_slot] = nums2[idx_nums2]
                idx_nums2 -= 1
            free_slot -= 1
        
        



        