class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        a=0
        b=1
        c=0
        while a <= b and b<len(prices):
            if prices[a]<=prices[b]:
                c=max(c,prices[b]-prices[a])
                b+=1
            

            else:
                a+=1
            
        return c