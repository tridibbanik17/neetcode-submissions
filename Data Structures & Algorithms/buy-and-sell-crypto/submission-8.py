class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        copied = prices.copy()
        best_res = 0
        for i in range(len(prices)-1):
            best_profit = 0
            for j in range(i+1,len(copied)):
                profit = copied[j] - prices[i]
                if profit > best_profit:
                    best_profit = profit
            if best_profit > best_res:
                best_res = best_profit
        return best_res
        

                
