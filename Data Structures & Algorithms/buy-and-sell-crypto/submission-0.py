class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        hashmap = {}
        for i in range(len(prices)):
            hashmap[i] = i

        buy = 0
        max_profit = 0
        for i in range(1, len(prices)):

            profit = prices[i] - prices[buy]

            if profit > max_profit:
                max_profit = profit
            
            if prices[i] < prices[buy]:
                buy = i
        return max_profit 
        