class MinStack:
    # each element in the stack just needs to remember the minimum of everything that came before it
    def __init__(self):
            self.stack = []
            # this is a list of pairs [value, min so far]

    def push(self, value: int) -> None:
        if self.stack:
            self.stack.append([value, min(value, self.stack[-1][1])])
        else:
            self.stack.append([value, value])
        
    def pop(self) -> None:
        self.stack.pop()
    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        else:
            return None
    def getMin(self) -> int:
        return self.stack[-1][1]
    
class MinStack2:


    def __init__(self):
        self.stack = [] # stores triples [value, is minimum?, previous minimum location relative to current]

    def push(self, value: int) -> None:
        # if stack currently empty
        if not self.stack:
            self.stack.append([value, True, -1])
            return None
        # if stack currently non-empty
        if value < self.getMin():
            # update minimum
            self.stack.append([value, True, self.stack[-1][-1] - 1])
        else:
            # last one is min
            if self.stack[-1][1]:
                self.stack.append([value, False, -1])
            else:
                self.stack.append([value, False, self.stack[-1][-1] - 1])

    def pop(self) -> None:
        if self.stack:
            self.stack.pop()

    def top(self) -> int:
        if self.stack:
            return self.stack[-1][0]
        else:
            return None

    def getMin(self) -> int:
        # if stack empty
        if not self.stack:
            return None
        # if last one is minimum
        if self.stack[-1][1]:
            return self.stack[-1][0]
        # otherwise
        else:
            return self.stack[self.stack[-1][-1] - 1][0]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()


input_ins = ["MinStack","push","push","push","push","getMin","pop","getMin","pop","getMin","pop","getMin"]
input_vals = [[],[2],[0],[3],[0],[],[],[],[],[],[],[]]
# input = [["MinStack","push","push","push","getMin","pop","top","getMin"], [[],[-2],[0],[-3],[],[],[],[]]]
output = []
for x, ins in enumerate(input_ins):
    if ins == "MinStack":
        obj = MinStack()
        output.append(None)
    elif ins == "push":
        output.append(obj.push(input_vals[x][0]))
    elif ins == "getMin":
        output.append(obj.getMin())
    elif ins == "pop":
        output.append(obj.pop())
    elif ins == "top":
        output.append(obj.top())
    continue

print(output)

print