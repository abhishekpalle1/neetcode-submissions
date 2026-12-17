class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # [10,1,5,6,7,1]
        l = 0
        maxProfit = 0

        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                maxProfit = max(maxProfit, prices[r] - prices[l])

        return maxProfit

        