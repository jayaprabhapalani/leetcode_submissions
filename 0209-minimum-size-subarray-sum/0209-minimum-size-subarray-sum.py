class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        
        n=len(nums)
        l=0
        min_win=float('inf')
        cnt=0

        for r in range(n):

            
            cnt+=nums[r]
            
            while cnt>=target:
                min_win=min(min_win,r+1-l)
                cnt-=nums[l]
                l+=1
        return 0 if min_win == float('inf') else min_win

            


        