class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        left = 0
        max_profit = 0

        for right in range(1, len(prices)):

            if prices[right] > prices[left]:
                profit = prices[right] - prices[left]
                if profit > max_profit:
                    max_profit = profit
            else:
                left = right

        if max_profit > 0:
            return max_profit
        else:
            return 0
