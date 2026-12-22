class Solution:
    # to reduce space complexity from the solution below, we can 
    # use the expand from center algorithm
    def longestPalindrome_expand(self, s: str) -> str:
        start = end = 0

        def expand(left: int, right: int) -> tuple[int, int]:
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right  # Exclusive end

        for i in range(len(s)):
            for left, right in (expand(i, i), expand(i, i + 1)):
                if right - left > end - start:
                    start, end = left, right

        return s[start:end]

    
    # times: O(n^2), space: O(n^2)
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        DP = [[None for _ in range(n)] for _ in range(n)]
        # DP[i][j] = True if the substring (i,j) is palindromic
        for i in range(n - 1):
            DP[i+1][i] = True
        for i in range(n):
            DP[i][i] = True
        longest_indices = []
        for l in range(2, n + 1):
            for i in range(n - l + 1):
                j = i + l - 1
                DP[i][j] = (s[i] == s[j]) and DP[i + 1][j - 1]
                if DP[i][j]:
                    longest_indices = [i,j]
        if longest_indices:
            return s[longest_indices[0]:longest_indices[1] + 1] 
        return s[0]

s = "babad"
print(Solution().longestPalindrome(s))