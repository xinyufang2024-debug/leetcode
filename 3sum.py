class Solution:
    # sort the array first and use two pointers to avoid dictionaries
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        output = []
        n = len(nums)
        nums.sort()
        # loop over the smallest n - 2 elements
        for i in range(0, n - 2):
            x = nums[i]
            if x > 0: # the smallest value cannot be positive
                break
            if i > 0 and nums[i] == nums[i - 1]: # skip duplicate elements for x
                continue
            left = i + 1 # pointer to second element
            right = n - 1
            while left < right:
                # can improve this by setting 
                total = x + nums[left] + nums[right]
                # y = nums[left]
                # z = nums[right]
                # if x + y + z == 0:
                if total == 0:
                    output.append([x,y,z])
                    left += 1
                    right -= 1
                    while(left < right and nums[left - 1] == nums[left]):
                        left += 1
                    while(right > left and nums[right + 1] == nums[right]):    
                        right -= 1
                # elif x + y + z < 0:
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return output

    # uses a set to deduplicate outputs and a dictionary to do the two sum part
    def threeSum2(self, nums: list[int]) -> list[list[int]]:
        output = set()
        n = len(nums)
        seen = {}
        used_x = {}

        for i, x in enumerate(nums):
            if x in used_x:
                continue
            used_x[x] = 0
            for j in range(i+1, n):
                z = nums[j]
                y = -x-z
                if y in seen and seen[y]>i and seen[y]<j:
                    output.add(tuple(sorted([x, y, z])))
                seen[z] = j
        output = list(output)
        output = [list(x) for x in output]
        return list(output)

nums = [-1,0,1,2,-1,-4]
answer = Solution().threeSum2(nums)
print(answer)