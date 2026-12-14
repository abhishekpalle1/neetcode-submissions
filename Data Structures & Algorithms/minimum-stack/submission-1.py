class MinStack:

    # stack = [1, 2, 0]
    # minStack = [1, 1, 0]

    def __init__(self):
        self.stack = []
        self.minStack = []
        return None
        
    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.minStack) == 0:
            self.minStack.append(val)
        else:
            self.minStack.append(min(self.minStack[-1], val))
        return None

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        return None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        
