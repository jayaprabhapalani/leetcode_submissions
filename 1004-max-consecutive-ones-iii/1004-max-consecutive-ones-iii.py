class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        
        l=0
        cnt=0
        max_cnt=0

        for r in range(len(nums)):
            
            if nums[r]==0:
                cnt+=1
            
            while cnt>k:
                if nums[l]==0:
                    cnt-=1
                l+=1
            
            max_cnt=max(max_cnt,r-l+1)
        
        return max_cnt