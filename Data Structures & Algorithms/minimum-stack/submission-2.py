class MinStack:

    def __init__(self):
        self.stack=[]
        self.minTracker=[]
        self.min= float("inf")
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if (val<self.min):
            self.min=val
        self.minTracker.append(self.min)
        

    #this just doesn't return top element
    def pop(self) -> None:
        element = self.stack.pop()
        self.minTracker.pop()
        if (len(self.minTracker)==0):
            self.min=float("inf")
        else:
            self.min=self.minTracker[-1]

    # this peeks at top element without removing it from stack
    def top(self) -> int:
        element = self.stack[-1]
        return element
        
        

    def getMin(self) -> int:
        return self.minTracker[-1]

        
