class Solution:
    def isValid(self, s: str) -> bool:
         # use a dictionary to check open/close and match
         match = {'(':')', '[':']', '{':'}'}
         stack = [] # use this to store closed brackets
         for c in reversed(s):
            # if close bracket
            if c not in match:
                stack.append(c)
            # if open bracket
            else:
                if bool(stack) and stack[-1] == match[c]:
                    stack.pop()
                else:
                    return False
         return not stack # true iff stack is empty

    def isValid2(self, s: str) -> bool:
        # use two stacks?
        # first stack = original string
        # start from end of string, pop into second stack
        # if the last popped character matches a close bracket, pop the pair
        # if encounter incorrect open bracket, return False
        # in the end, check if both stacks are empty
        n = len(s)
        s1 = list(s)
        s2 = []

        def isPair(a: str, b: str) -> bool:
            if [a,b] == ['(',')'] or [a,b] == ['[',']'] or [a,b] == ['{','}']:
                return True
            return False
        def isClose(a: str) -> bool:
            if a == ')' or a == ']' or a == '}':
                return True
            return False
        def isOpen(a: str) -> bool:
                    if a == '(' or a == '[' or a == '{':
                        return True
                    return False

        for i in range(n-1, -1, -1):
            c = s1[i]
            # if see a closed bracket, pop into s2
            if isClose(c): 
                s2.append(c)
                continue
            if isOpen(c): 
                if bool(s2) and isPair(s1[i], s2[-1]):
                    s2.pop()
                    continue
                else: # incorrect open bracket
                     return False

        # check if s2 is empty
        if not bool(s2):
            return True
        else:
             return False
    


s = "([))"
answer = Solution().isValid(s)
print(answer)