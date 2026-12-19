class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        
        # [5,6,2,4,1]
        stack = []
        res = prices

        for i in range(len(prices)):

            while stack and prices[i] <= prices[stack[-1]]:
                idx = stack.pop()
                res[idx] -= prices[i]

            stack.append(i)

        return res