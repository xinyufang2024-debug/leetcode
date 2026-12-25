class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0
        if amount in coins:
            return 1
        if amount < min(coins):
            return -1
        
        DP = [None for _ in range(0, amount + 1)]
        DP[0] = 0
        for x in [c for c in coins if c <= amount]:
            DP[x] = 1
        for x in range(1, min(min(coins), amount)):
            DP[x] = -1
        for x in range(1, amount + 1):
            if DP[x] != None:
                continue
            minus_one_coin = [DP[x - c] for c in coins if x - c >= 0 and DP[x - c] >= 0]
            if not minus_one_coin:
                DP[x] = -1
            else:
                DP[x] = 1 + min(minus_one_coin)
        print(DP)
        return DP[amount]
        
        

    # def coinChange_recursive(self, coins: list[int], amount: int) -> int:
    #     # idea: DP, use recursive formula: number[N] = min(number[N-coins[i]]) + 1
    #     if amount == 0:
    #         return 0
    #     if amount in coins:
    #         return 1
    #     if amount < min(coins):
    #         return -1
    #     recursive = [self.coinChange(coins, amount - x) for x in coins]
    #     recursive_drop_negatives = [x for x in recursive if x >= 0]
    #     if not recursive_drop_negatives:
    #         return -1
    #     else:
    #         return 1 + min(recursive_drop_negatives)

coins = [1,2147483647]
amount = 2
print(Solution().coinChange(coins, amount))
        
