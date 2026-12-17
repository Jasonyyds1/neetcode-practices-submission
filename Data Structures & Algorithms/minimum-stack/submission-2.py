class MinStack:

    def __init__(self):
        self.lst = []
        self.min = None

    def push(self, val: int) -> None:
        if len(self.lst) == 0:
            self.min = val
        self.lst.append((val, self.min))
        if val < self.min:
            self.min = val

    def pop(self) -> None:
        val, min = self.lst.pop()
        if len(self.lst) != 0:
            self.min = min 
        else:
            self.min = None 
        return val

    def top(self) -> int:
        val, min = self.lst[-1]
        return val

    def getMin(self) -> int:
        return self.min
