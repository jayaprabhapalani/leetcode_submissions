import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        # bs on ans
        # here the ans is hours --> speed - it can eat one per hour or 

        # so we need to find the validity on the given answer space --
        # write a logic -seperate func to check the logic 
        # use bs to check optimally on the answer space-- here find the first occurance

        l=1
        r=max(piles)
        while l<=r:
            mid=l+(r-l)//2
            if self.is_valid(mid,piles,h):
                r=mid-1
            else:
                l=mid+1
        return l


    def is_valid(self,mid,piles,h):
        ans=0
        for i in piles:
            ans+=math.ceil(i/mid)
        return ans<=h
        