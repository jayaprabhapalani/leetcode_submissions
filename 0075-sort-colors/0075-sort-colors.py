class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        l=0
        r=len(nums)-1
        m=0
        # not normal 2 ptrs- dutch flag
        # calculate the mid -->
        # if it is 0 then swap it with left ptr
        # if it is 1 leave it as it is
        # if it is 2 swap it with right ptr
        while m<=r:
            

            if nums[m]==0:
                nums[l],nums[m]=nums[m],nums[l]
                l+=1
                m+=1
            elif nums[m]==1:
                m+=1
            else:
                nums[r],nums[m]=nums[m],nums[r]
                r-=1
            

        