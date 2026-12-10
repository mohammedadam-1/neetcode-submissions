class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        n = len(prices)

        left = 0
        
        max_profit = 0
        for i in range(n-1):
            right = n-1
            while i < right:
                profit = prices[right] - prices[i]
                right -= 1
                if profit > max_profit:
                    max_profit = profit

    
        if max_profit > 0:
            return max_profit
        else:
            return 0
            
