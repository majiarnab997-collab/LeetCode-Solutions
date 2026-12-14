class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # buy_date=min(prices)
        # index_buy_day=prices.index(buy_date)
        # selling_date=0
        # if index_buy_day==len(prices)-1:
        #     return 0 
        # else:
        #     for i in range(index_buy_day+1,len(prices)):
        #         if selling_date<prices[i]:
        #             selling_date=prices[i]
        # return selling_date-buy_date
        # list_of_profit=[0]
        # for i,k in enumerate(prices):
        #     index_i=i
        #     for j in range(index_i+1,len(prices)):
        #         profit=prices[j]-k
        #         if list_of_profit[-1]<profit:
        #             list_of_profit[0]=profit
                
        # if list_of_profit[0]==0:
        #     return 0
        # return list_of_profit[0]
        min_price=prices[0]
        max_profit=0
        for i in prices:
            if min_price>i:
                min_price=i 
            if i-min_price>max_profit:
                max_profit=i-min_price

        return max_profit

        
        