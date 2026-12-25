# return k-th largest element in nums without sorting
import heapq
import random

class Solution:
    # use quick find
    # start from a random pivot, compute the number of elements bigger than and equal to pivot
    # go to the larger part or smaller part accordingly and repeat
    def findKthLargest_quickfind(self, nums: list[int], k: int) -> int:
        current = nums
        while True:
            pivot = random.choice(current)
            # avoid bad performance for certain types of input

            large = [x for x in current if x > pivot]
            equal = [x for x in current if x == pivot]
            small = [x for x in current if x < pivot]

            if len(large) >= k:
                current = large
            elif len(large) < k and len(large) + len(equal) >= k:
                return pivot
            else: 
                current = small
                k = k - len(large) - len(equal)
            print(current, k)


    # heap solution 
    # idea: make a min-heap and keep track of the largest k elements;
    # whenever we see a number bigger than the minimum of the heap, add it to the heap and pop the minimum element
    # pushing into heap takes log k, so time complexity is n log k
    # space complexity is k
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heap = []
        size = 0
        for x in nums:
            if size < k:
                heapq.heappush(heap, x)
                minimum = heap[0]
                size = size + 1
                continue
            elif x > minimum:
                heapq.heappop(heap)
                heapq.heappush(heap, x)
                minimum = heap[0]
            # print(heap)
            # print("minimum = ", minimum)
            # if size == k and x <= minimum, discard x
        return heapq.heappop(heap)


nums = [3,2,1,5,6,4]
k = 2

# nums = [3,2,3,1,2,4,5,5,6]
# k = 4
print(Solution().findKthLargest_quickfind(nums, k))