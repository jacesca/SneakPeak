"""
Find the greatest profitable.
You have a stock and it can be sold on the next day, but should it be sold?
Once Sold, it can be buy it again.
[2, 4, 1, 5, 7] --> 4 - 1 + 10 >> it has been adquired when value=2,
                                  sold it when value=4
                                  and buy it again when value=1
                                  and sold it again when value=7
"""
from typing import List

# you can write to stdout for debugging purposes, e.g.
# print("this is a debug message")


# Return your counterexample here.
def generate_counterexample() -> List[int]:
    # prices = [6, 5, 4, 3, 2, 1]  # 5
    prices = [2, 4, 1, 5, 7]  # 10
    return prices


# Fix the function below, so it does not contain a bug.
def solution(prices: List[int]) -> int:
    if prices == sorted(prices, reverse=True):
        return prices[1]

    # Add two extra elements to the prices list at the beginning and end with value 0.
    prices = [0] + prices + [0]
    N = len(prices)

    # Checks if the current day should be a selling opportunity.
    def should_sell(i):
        return prices[i] > prices[i - 1] and prices[i] >= prices[i + 1]

    # Checks if the current day should be a buying opportunity.
    def should_buy(i):
        return prices[i] < prices[i - 1] and prices[i] <= prices[i + 1]

    # Start with the assumption that we want to sell first.
    want_to_sell = True
    total_profit = 0

    for i in range(2, N - 1):
        if want_to_sell and should_sell(i):
            total_profit += prices[i]
            # After selling, we set want_to_sell to False to indicate that we want to buy next.
            want_to_sell = False
        elif not want_to_sell and should_buy(i):
            total_profit -= prices[i]
            # After buying, we set want_to_sell to True to indicate that we want to sell next.
            want_to_sell = True

    return total_profit


if __name__=='__main__':
    data = generate_counterexample()
    result = solution(data)
    print(data, result, sep='\n')
