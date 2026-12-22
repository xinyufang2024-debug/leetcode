class Solution:
    def lengthOfLongestSubstring2(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0
        # use only one dictionary to keep track of when a character was last seen
        last_seen = {}
        max_len = 1
        start = 0
        for i, x in enumerate(s):
            # detect repeated character
            if x in last_seen:
                start = max(start, last_seen[x] + 1) # if last seen in the current substring, move to the next substring

            # update last seen for this character
            last_seen[x] = i
            max_len = max(max_len, i - start + 1)
            print("current = ", x, ", max_len = ", max_len)

        return max_len

    # This solution is slow because it rebuilds a new dictionary every time a new substring is being checked, so some of the characters get added to a dictionary multiple times
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n == 0:
            return 0

        max_len = 1
        start = 0 # starting index of the next substring to be checked

        while start < n:
            substring = {} # dictionary storing current substring to be checked
            for i in range(start, n):
                c = s[i]
                # check if this character has already appeared in the substring
                if c in substring:
                    max_len = max(max_len, i - start) # update max_len if longer substring found
                    # print("max updated:", max_len)
                    start = substring[c] + 1 # next substring to check starts after the duplicated character
                    break
                else:
                    substring[c] = i
                    # print(c)
                if i == n-1:
                    max_len = max(max_len, i - start + 1)
                    # print("max updated (hitting end):", max_len)
                    start = n
            # print("Another substring checked, current max = ", max_len)
        
        return max_len

answer = Solution().lengthOfLongestSubstring2("mqqweq")
print(answer)