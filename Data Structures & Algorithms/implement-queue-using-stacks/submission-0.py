from collections import deque
class MyQueue:

    def __init__(self):
        self.temp_hold = deque()
        self.main = deque()

    def push(self, x: int) -> None:
        self.main.append(x)

    def pop(self) -> int:
        while self.main:
            self.temp_hold.append(self.main.pop())
        x= self.temp_hold.pop()
        while self.temp_hold:
            self.main.append(self.temp_hold.pop())
        return x
    def peek(self) -> int:
        while self.main:
            self.temp_hold.append(self.main.pop())
        x= self.temp_hold[-1]
        while self.temp_hold:
            self.main.append(self.temp_hold.pop())
        return x

    def empty(self) -> bool:
        return len(self.main) == 0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()