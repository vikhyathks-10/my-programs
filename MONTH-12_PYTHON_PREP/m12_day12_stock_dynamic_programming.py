
from typing import List


# --------------------------------------------------
# 56. BEST TIME TO BUY AND SELL STOCK II
# UNLIMITED TRANSACTIONS
# --------------------------------------------------

def stock_max_profit_ii(prices: List[int]) -> int:

    if any(price < 0 for price in prices):
        raise ValueError("Stock prices must be non-negative.")

    profit = 0

    for i in range(1, len(prices)):

        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]

    return profit


# --------------------------------------------------
# 57. BEST TIME TO BUY AND SELL STOCK III
# AT MOST TWO TRANSACTIONS
# --------------------------------------------------

def stock_max_profit_iii(prices: List[int]) -> int:

    if any(price < 0 for price in prices):
        raise ValueError("Stock prices must be non-negative.")

    if not prices:
        return 0

    NEG_INF = -(10**30)

    # Maximum profit after each state.
    buy1 = NEG_INF
    sell1 = 0

    buy2 = NEG_INF
    sell2 = 0

    for price in prices:

        buy1 = max(buy1, -price)

        sell1 = max(sell1, buy1 + price)

        buy2 = max(buy2, sell1 - price)

        sell2 = max(sell2, buy2 + price)

    return sell2


# --------------------------------------------------
# 58. BEST TIME TO BUY AND SELL STOCK IV
# AT MOST K TRANSACTIONS
# --------------------------------------------------

def stock_max_profit_iv(k: int, prices: List[int]) -> int:

    if k < 0:
        raise ValueError("Number of transactions cannot be negative.")

    if any(price < 0 for price in prices):
        raise ValueError("Stock prices must be non-negative.")

    n = len(prices)

    if n == 0 or k == 0:
        return 0

    # If k is large enough, transactions are effectively unlimited.
    if k >= n // 2:
        return stock_max_profit_ii(prices)

    NEG_INF = -(10**30)

    # hold[t] = maximum profit after buying,
    # having completed t previous transactions.
    #
    # cash[t] = maximum profit after selling,
    # having completed t transactions.
    hold = [NEG_INF] * (k + 1)
    cash = [0] * (k + 1)

    for price in prices:

        previous_hold = hold[:]
        previous_cash = cash[:]

        for transactions in range(k + 1):

            # Buy a stock.
            if transactions == 0:
                hold[transactions] = max(
                    previous_hold[transactions],
                    -price
                )

            else:
                hold[transactions] = max(
                    previous_hold[transactions],
                    previous_cash[transactions - 1] - price
                )

            # Sell a stock.
            if transactions > 0:
                cash[transactions] = max(
                    previous_cash[transactions],
                    previous_hold[transactions] + price
                )

    return max(cash)


# --------------------------------------------------
# 59. BEST TIME TO BUY AND SELL STOCK WITH COOLDOWN
# --------------------------------------------------

def stock_max_profit_cooldown(prices: List[int]) -> int:

    if any(price < 0 for price in prices):
        raise ValueError("Stock prices must be non-negative.")

    if not prices:
        return 0

    NEG_INF = -(10**30)

    # Initial states before processing the first day.
    hold = -prices[0]
    sold = NEG_INF
    rest = 0

    for price in prices[1:]:

        # Save previous states before updating.
        previous_hold = hold
        previous_sold = sold
        previous_rest = rest

        # Continue holding or buy after a rest day.
        hold = max(
            previous_hold,
            previous_rest - price
        )

        # Sell the stock held on the previous day.
        sold = previous_hold + price

        # Continue resting or enter rest after selling.
        rest = max(
            previous_rest,
            previous_sold
        )

    return max(sold, rest)


# --------------------------------------------------
# 60. BEST TIME TO BUY AND SELL STOCK WITH TRANSACTION FEE
# --------------------------------------------------

def stock_max_profit_with_fee(
    prices: List[int],
    fee: int
) -> int:

    if any(price < 0 for price in prices):
        raise ValueError("Stock prices must be non-negative.")

    if fee < 0:
        raise ValueError("Transaction fee cannot be negative.")

    if not prices:
        return 0

    # Maximum profit while holding a stock.
    hold = -prices[0]

    # Maximum profit while not holding a stock.
    cash = 0

    for price in prices:

        previous_hold = hold
        previous_cash = cash

        # Buy or continue holding.
        hold = max(
            previous_hold,
            previous_cash - price
        )

        # Sell or continue holding cash.
        # Transaction fee is deducted when selling.
        cash = max(
            previous_cash,
            previous_hold + price - fee
        )

    return cash


# --------------------------------------------------
# RUN ALL FIVE PROGRAMS
# --------------------------------------------------

def run_all() -> None:

    print("\n56. Stock II - Unlimited Transactions")

    prices = [7, 1, 5, 3, 6, 4]

    print("Prices:", prices)
    print("Maximum Profit:", stock_max_profit_ii(prices))

    print("\n57. Stock III - At Most Two Transactions")

    prices = [3, 3, 5, 0, 0, 3, 1, 4]

    print("Prices:", prices)
    print("Maximum Profit:", stock_max_profit_iii(prices))

    print("\n58. Stock IV - At Most K Transactions")

    k = 2
    prices = [2, 4, 1, 7]

    print("Maximum Transactions:", k)
    print("Prices:", prices)
    print("Maximum Profit:", stock_max_profit_iv(k, prices))

    print("\n59. Stock with Cooldown")

    prices = [1, 2, 3, 0, 2]

    print("Prices:", prices)
    print(
        "Maximum Profit:",
        stock_max_profit_cooldown(prices)
    )

    print("\n60. Stock with Transaction Fee")

    prices = [1, 3, 2, 8, 4, 9]
    fee = 2

    print("Prices:", prices)
    print("Transaction Fee:", fee)
    print(
        "Maximum Profit:",
        stock_max_profit_with_fee(prices, fee)
    )


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

def main() -> None:

    while True:

        print("\n========== MONTH 12 DAY 12 ==========")
        print("56. Stock II - Unlimited Transactions")
        print("57. Stock III - At Most Two Transactions")
        print("58. Stock IV - At Most K Transactions")
        print("59. Stock with Cooldown")
        print("60. Stock with Transaction Fee")
        print("61. Run All Programs")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "56":

            prices = list(map(
                int,
                input("Enter stock prices: ").split()
            ))

            print(
                "Maximum Profit:",
                stock_max_profit_ii(prices)
            )

        elif choice == "57":

            prices = list(map(
                int,
                input("Enter stock prices: ").split()
            ))

            print(
                "Maximum Profit:",
                stock_max_profit_iii(prices)
            )

        elif choice == "58":

            k = int(input("Enter maximum transactions: "))

            prices = list(map(
                int,
                input("Enter stock prices: ").split()
            ))

            print(
                "Maximum Profit:",
                stock_max_profit_iv(k, prices)
            )

        elif choice == "59":

            prices = list(map(
                int,
                input("Enter stock prices: ").split()
            ))

            print(
                "Maximum Profit:",
                stock_max_profit_cooldown(prices)
            )

        elif choice == "60":

            prices = list(map(
                int,
                input("Enter stock prices: ").split()
            ))

            fee = int(input("Enter transaction fee: "))

            print(
                "Maximum Profit:",
                stock_max_profit_with_fee(prices, fee)
            )

        elif choice == "61":
            run_all()

        elif choice == "0":
            print("Exiting Month 12 Day 12. Keep practising!")
            break

        else:
            print("Invalid choice. Please select 0 or 56–61.")


if __name__ == "__main__":
    main()
