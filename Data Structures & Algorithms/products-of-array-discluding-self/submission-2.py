class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        a=1
        z=0
        for i in nums:
            if i!=0:
                a=a*i
            else:
                z+=1
        for i in range (len(nums)):
            if z>0 and nums[i]!=0:
                nums[i]=0
            elif z>1 :
                nums[i]=0
            elif z>0 and nums[i]==0:
                nums[i]=a
            else:
                nums[i]=a//nums[i]

        return nums
