class Solution:
    def maxArea(self, height: list[int]) -> int:
        l=0
        r=len(height)-1
        ans=0

        while l<r:
            # just cal the max area- height is min(l,r) and width is r-l
            h=min(height[l],height[r])
            w=r-l
            area=w*h
            ans=max(ans,area)

            # how to move ptrs now- just move the min val ptr
            if height[l]<height[r]:
                l+=1
            else:
                r-=1
        return ans
