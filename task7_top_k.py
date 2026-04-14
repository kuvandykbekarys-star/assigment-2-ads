import heapq
from collections import Counter

def topKFrequent(nums, k):
    freq = Counter(nums)
    heap = []
    for num, count in freq.items():
        heapq.heappush(heap, (count, num))
        if len(heap) > k:
            heapq.heappop(heap)
    return [num for count, num in heap]

print(topKFrequent([1, 1, 1, 2, 2, 3], 2))
print(topKFrequent([1], 1))