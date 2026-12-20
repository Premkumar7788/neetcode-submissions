class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        nums.sort()
        d=list(set(nums))
        d.sort()
        a=1
        t=1
        for i in range (len(d)-1):
            if d[i]+1==d[i+1]:
                t+=1
                a=max(a,t)
            else:
                t=1
        
        if len(nums)>0:
            return a
        else:
            return 0