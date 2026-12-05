class Solution:
    def maxArea(self, heights: List[int]) -> int:
        a=0
        b=len(heights)-1
        ar=0
        while a!=b:
            temp=min(heights[a],heights[b])*(b-a)
            ar=max(ar,temp)
            if(heights[a]<heights[b]):
                a+=1
            else:
                b-=1
        return ar
        