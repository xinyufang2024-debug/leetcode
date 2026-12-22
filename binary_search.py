class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # binary search
        n = len(nums)
        left = 0
        right = n - 1
        while right - left >= 0:
            length = right - left
            index = left + length // 2
            if target == nums[index]:
                return index
            if target < nums[index]: # go to the left
                right = index - 1
            elif target > nums[index]: # go to the right
                left = index + 1
        return -1

# nums = [-1,0,3,5,9,12]
# target = 9
nums = [-1,0,3,5,9,12]
target = 2
print(Solution().search(nums, target))