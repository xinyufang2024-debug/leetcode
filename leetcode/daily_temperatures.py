class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        # use an auxiliary stack to store decreasing sequences
        # pop when a higher temperature is seen and record answers
        days = [0 for x in temperatures]
        stack = []
        for i, x in enumerate(temperatures):
            # if x > last temperature in stack
            # start popping from top of stack
            # if stack and x > stack[-1][1]: -- this can be removed since the while checks it
            while stack and stack[-1][1] < x:
                days[stack[-1][0]] = i - stack[-1][0] 
                stack.pop()
            # now either stack is empty or temperature decreases, so add the next temperature to stack
            stack.append([i, x])
        # any answer not updated remains 0
        return days

temperatures = [73,74,75,71,69,72,76,73]
temp2 = [30,40,50,60]
answer = Solution().dailyTemperatures(temp2)
print(answer)
