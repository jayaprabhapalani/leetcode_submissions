from collections import Counter
class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        n=len(nums)
        ans=0
        win_sum=sum(nums[:k])
        frq=Counter(nums[:k])
        
        if len(frq)==k:
            ans=win_sum

        for i in range(k,n):

            outgoing=nums[i-k]
            incoming=nums[i]

            win_sum+=incoming-outgoing

            frq[incoming]+=1
            
            frq[outgoing]-=1
            if frq[outgoing]==0:
                del frq[outgoing]
            
            if len(frq)==k:
                ans=max(ans,win_sum)
                
        return ans
            


        