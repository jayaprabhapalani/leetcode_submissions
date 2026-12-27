class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
        ps=0
        frq={0:1}
        cnt=0

        for num in nums:
            ps+=num
            rem=ps%k

            if rem in frq:
                cnt+=frq[rem]
            
            frq[rem]=frq.get(rem,0)+1
        return cnt