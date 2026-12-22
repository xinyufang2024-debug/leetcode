class Solution:
    # Do this in O(1) space (not counting the output array)
    def productExceptSelf2(self, nums: list[int]) -> list[int]:
        n = len(nums)
        output = [1 for i in range(0, n)]
        # compute prefix product
        for i in range(1, n):
            output[i] = output[i - 1] * nums[i - 1]
        # compute suffix product
        cur_suf = 1
        for i in range(n-1, -1, -1):
            output[i] = output[i] * cur_suf
            cur_suf = cur_suf * nums[i]
        return output

    # Complexity: time O(n), space O(n)
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pre = [1] * n
        suf = [1] * n
        for i in range(1, n):
            pre[i] = pre[i - 1] * nums[i - 1]
            suf[n - 1 - i] = suf[n - i] * nums[n - i]

        output = [pre[i]*suf[i] for i in range(0, n)]
        return output

answer = Solution().productExceptSelf2([1,2,3,4])
print(answer)


