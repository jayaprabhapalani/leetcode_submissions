class Solution:
    def totalFruit(self, fruits: list[int]) -> int:

        #sliding window -- shrink (l) and expand(r)
        # max window- best pick --
        # we have only 2 basket - the max lenght of the frq map should be 2

        l=0
        best_pick=0
        frq={}

        #if     

        for r in range(len(fruits)):
            # so just incr the cnt of fruits when the frq baskect has less than 2 fruits 
            frq[fruits[r]]=frq.get(fruits[r],0)+1
            
            # if the the baskect has more than 2 fruits , then remove the previous one by removing left ptrs one
            while len(frq)>2:
                
                frq[fruits[l]]-=1
                if frq[fruits[l]]==0:
                    del frq[fruits[l]]
                l+=1
            best_pick=max(best_pick,r-l+1)
        return best_pick
