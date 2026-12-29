import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) < 1:
            return nums

        buckets = {} #create n buckets (number:quantity) {1:1, 2:2, 3:3}
        for i in nums: #counts the quantity of items
            if i not in buckets:
                buckets[i] = 1
            else:
                buckets[i] += 1

        minheap = [(-count, val) for val, count in buckets.items()]
        heapq.heapify(minheap)
        result = []
        
        for i in range(k):
            result.append(heapq.heappop(minheap)[1])

        return result