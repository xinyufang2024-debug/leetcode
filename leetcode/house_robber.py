class Solution:
    def rob(self, nums: list[int]) -> int:
        # solve for each prefix sub-interval
        n = len(nums)
        if n == 1:
            return nums[0]
        DP = [0] * n # DP[i] = max rob amount from houses 0, ..., i
        DP[0] = nums[0]
        DP[1] = max(nums[0], nums[1])
        for i in range(2, n):
            DP[i] = max(DP[i - 1], nums[i] + DP[i - 2])
        return DP[n - 1]

    # slow solution that solves for every sub-interval
    def rob2(self, nums: list[int]) -> int:
        n = len(nums)
        DP = [[0 for _ in range(n)] for _ in range(n)]# DP[i][j] = max robbing amount in the sublist i, i+1, ..., j
        # we will only use the part j >= i

        # each length 1 block
        for i in range(0, n):
            DP[i][i] = nums[i]
            
        # each length 2 block    
        for i in range(0, n - 1):
            DP[i][i+1] = max(nums[i], nums[i + 1])


        for l in range(2, n):
            # fill in the value for each length l + 1 block
            for i in range(0, n - l):
                DP[i][i + l] = max(DP[i + 1][i + l], nums[i] + DP[i + 2][i + l])

        return DP[0][n - 1]

nums = [1,2,3,1]
print(Solution().rob(nums))