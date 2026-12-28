"""Q4. Coin Change (Medium) You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money. Return the fewest number of coins needed to make up that amount. If that amount cannot be made up by any combination, return each coin. Constraints: 1 ≤ coins.length ≤ 12, Example: coins = [1, 2, 5], −1 . Assume an infinite supply of 1 ≤ coins[i] ≤ 231 − 1, 0 ≤ amount ≤ 104 amount = 11 → Output: 3 ( 5 + 5 + 1) Expected Complexity: O(n × amount) time."""
class Solution:
    def coinChange(self, coins, amount):
        BIG = amount + 1
        need = [0] + [BIG] * amount
        for c in coins:
            for a in range(c, amount + 1):
                if need[a - c] + 1 < need[a]:
                    need[a] = need[a - c] + 1
        return need[amount] if need[amount] < BIG else -1
