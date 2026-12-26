class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        new_list=sorted(nums)
        #print(new_list)
        for i in range (len(nums)-2):
            if new_list[i]>0:
                break
            if i>0 and new_list[i]==new_list[i-1]:
                continue
            l=i+1
            r=len(nums)-1
            while l<r:
                summ=new_list[i]+new_list[l]+new_list[r]
                
                
                if summ<0:
                    l+=1
                elif summ>0:
                    r-=1
                else:
                    ans.append([new_list[i],new_list[l],new_list[r]])
                    left_val=new_list[l]
                    right_val=new_list[r]
                    while l<r and new_list[l]==left_val:
                        l+=1
                    while l<r and new_list[r]==right_val:
                        r-=1
                
                
        return ans

                

        