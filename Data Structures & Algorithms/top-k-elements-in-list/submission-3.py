class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        a=[]
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        s=dict(sorted(d.items(),key=lambda item: item[1],reverse=True))

        for i in s:
            a.append(i)
        b=[0]*k
        for i in range(0,k):
            b[i]=a[i]
        return b