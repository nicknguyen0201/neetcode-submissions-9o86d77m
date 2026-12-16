from collections import deque
class MyStack:
    """
    high level 
    q1 = [2]
    q2 = [1]

    stack = [ 1, 2]
    """
    def __init__(self):
        self.main_queue = deque()
        self.landing_queue = deque()
    def push(self, x: int) -> None:
        self.landing_queue.append(x)
        while self.main_queue:
            self.landing_queue.append(self.main_queue.popleft())
        self.landing_queue, self.main_queue = self.main_queue, self.landing_queue
    def pop(self) -> int:
        return self.main_queue.popleft()

    def top(self) -> int:
        return self.main_queue[0]

    def empty(self) -> bool:
        return len(self.main_queue) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()