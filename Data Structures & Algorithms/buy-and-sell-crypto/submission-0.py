class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low= prices[0]
        res = 0
        for p in prices :
            profit = p-low
            low = min(low,p)
            res = max(res,profit)
        return res 