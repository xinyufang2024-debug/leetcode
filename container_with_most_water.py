class Solution:
    def maxArea(self, height: list[int]) -> int:
        maxVol = 0
        n = len(height) 
        left = 0
        right = n - 1
        while(left < right):
            h1 = height[left]
            h2 = height[right]
            h = min(h1, h2)
            newVol = h * (right - left)
            if newVol > maxVol:
                maxVol = newVol
            if h1 <= h2:
                left += 1
            if h2 <= h1:
                right -= 1
        return maxVol

height = [1,8,6,2,5,4,8,3,7]
answer = Solution().maxArea(height)
print(answer)