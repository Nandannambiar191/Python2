def coin_change(coins, amount):
    # Initialize a table to store the minimum number of coins needed for each amount from 1 to the target.
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    # Solve subproblems for each amount from 1 to the target.
    for i in range(1, amount + 1):
        # Try using each coin denomination
        for coin in coins:
            if coin <= i:
                dp[i] = min(dp[i], 1 + dp[i - coin])

    if dp[amount] == float('inf'):
        return -1
    else:
        return dp[amount]

# Example usage
coins = [1, 2, 5]
amount = 11

result = coin_change(coins, amount)
print(f"The minimum number of coins needed: {result}")


"""--------------------------------------------------------------------------"""





def count(coins, n, sum):

    # If sum is 0 then there is 1
    # solution (do not include any coin)
    if (sum == 0):
        return 1

    # If sum is less than 0 then no
    # solution exists
    if (sum < 0):
        return 0

    # If there are no coins and sum
    # is greater than 0, then no
    # solution exist
    if (n <= 0):
        return 0

    # count is sum of solutions (i)
    # including coins[n-1] (ii) excluding coins[n-1]
    return count(coins, n - 1, sum) + count(coins, n, sum-coins[n-1])

# Driver program to test above function
coins = [1, 2, 3]
n = len(coins)
print(count(coins, n, 4))