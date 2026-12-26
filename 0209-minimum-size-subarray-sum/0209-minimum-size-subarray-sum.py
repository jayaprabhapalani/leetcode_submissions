class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        l=0
        min_win=float('inf')
        cnt=0

        for r in range(len(nums)):
            cnt+=nums[r]

            while cnt>=target:
                min_win=min(min_win,r-l+1)
                cnt-=nums[l]
                l+=1
        return 0 if min_win==float('inf') else min_win