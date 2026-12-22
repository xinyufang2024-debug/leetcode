import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # Idea: use a dictinoary to store the value-frequency pairs,
        # and a heap of size k to store the top k frequencies.
        # time complexity: O(n) for building dictionary, O(m) for heapifying frequencies (m=number of distinct frequencies), 
        # O(k log m) for popping k - 1 maximums and finding k-th largest frequency, O(n) for construction answer list
        # so in total, O(n)
        # space complexity: O(n) for both dictionary and heap
        dic = {}
        for x in nums:
            if x not in dic:
                dic[x] = 1
            else:
                dic[x] += 1

        # find the k-th largest frequency
        freqs = list(dic.values())
        print(freqs)

        heapq.heapify_max(freqs)
        for _ in range(1, k):
            f = heapq.heappop_max(freqs)
            print("popped frequency:", f)
        least_freq = heapq.heappop_max(freqs)
        print(least_freq)

        answer = []
        for x in dic:
            if dic[x] >= least_freq:
                answer.append(x)

        return answer

# nums = [1,1,1,2,2,3]
# k = 2

nums = [5,3,1,1,1,3,73,1]
k = 2

# nums = [5,2,5,3,5,3,1,1,3]
# k = 2
print(Solution().topKFrequent(nums, k))