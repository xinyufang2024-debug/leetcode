class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1      
        powers = {1: x} # i: the i-th power of x (i is a power of 2)
        exp = 2
        while exp <= abs(n):
            powers[exp] = powers[exp/2] * powers[exp/2]
            exp *= 2
        exp = exp / 2
        remainder = abs(n)
        answer = 1
        while remainder > 0:
            answer = answer * powers[exp]
            remainder -= exp
            exp = 1
            while exp <= remainder:
                exp *= 2
            exp = exp/2

        if n > 0:
            return answer
        else:
            return 1.0/answer
print(Solution().myPow(1.2, 3))

    # This naive solution is too slow
    # def myPow_slow(self, x: float, n: int) -> float:
    #     power = 1
    #     for _ in range(abs(n)):
    #         power *= x
    #     if n >= 0:
    #         return power
    #     else:
    #         return 1.0/power