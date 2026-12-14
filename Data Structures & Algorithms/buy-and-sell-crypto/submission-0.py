class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # [10,1,5,6,7,1]

        l, r = 0, 1
        maxPrice = 0

        while r < len(prices):
            if prices[r] > prices[l]:
                maxPrice = max(maxPrice, prices[r] - prices[l])
            else:
                l = r
            r += 1 

        return maxPrice


        