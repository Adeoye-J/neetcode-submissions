class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        profits = []

        for i, value in enumerate(prices):
            for j in prices[i+1:]:
                profits.append(j - value)
        
        if len(profits) < 1 or max(profits) < 0:
            return int(0)
        return max(profits)
        