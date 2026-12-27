class MinStack:

    def __init__(self):
        self.stk = []
        self.min_val = []

    def push(self, val: int) -> None:
        if not self.min_val or val <= self.min_val[-1]:
            self.min_val.append(val)
        self.stk.append(val)

    def pop(self) -> None:
        if self.stk:
            val = self.stk.pop()
            if val <= self.min_val[-1]:
                self.min_val.pop()

    def top(self) -> int:
        return self.stk[-1]
        

    def getMin(self) -> int:
        if self.min_val:
            return self.min_val[-1]
        return -1
        
