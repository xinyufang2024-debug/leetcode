class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        # idea:  O(m*n) time, use 4 boundary parameters that get updated whenever we make a turn
        left = 0
        up = 0
        down = len(matrix) - 1
        right = len(matrix[0]) - 1
        answer = [matrix[0][0]]
        i, j = 0, 0
        direction = "r" # r, d, l, u
        while right >= left and down >= up:
            if direction == "r":
                while j < right:
                    j += 1
                    answer.append(matrix[i][j])
                up += 1
                direction = "d"
            elif direction == "d":
                while i < down:
                    i += 1
                    answer.append(matrix[i][j])
                right -= 1
                direction = "l"
            elif direction == "l":
                while j > left:
                    j -= 1
                    answer.append(matrix[i][j])
                down -= 1
                direction = "u"
            else:
                while i > up:
                    i -= 1
                    answer.append(matrix[i][j])
                left += 1
                direction = "r"
        return answer


matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
print(Solution().spiralOrder(matrix))