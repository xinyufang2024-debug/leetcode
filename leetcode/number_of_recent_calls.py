# class RecentCounter:

#     def __init__(self):
#         self.requests = []
#         self.total = 0

#     def ping(self, t: int) -> int:
#         self.requests.append(t)
#         self.total = self.total + 1
#         position = self.total - 1
#         while position >= 0 and self.requests[position] >= t - 3000:
#             position = position - 1
#         # at the end of this loop, position = (index of the first request >= t - 3000) - 1
#         return self.total - 1 - position

# better version using deque: do not need to remember all the requests!
from collections import deque
class RecentCounter:
    def __init__(self):
        self.requests = deque()

    def ping(self, t: int) -> int:
        self.requests.append(t)

        while self.requests[0] < t - 3000:
            self.requests.popleft()

        return len(self.requests)

# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)