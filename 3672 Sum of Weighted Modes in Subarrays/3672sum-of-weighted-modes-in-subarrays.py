class Solution:
    def modeWeight(self, nums: List[int], k: int) -> int:
        freq = Counter(nums[:k])
        heapify((max_heap := [(-f, e) for e,f in freq.items()]))
        res = 0
        for right in range(k, len(nums)):
            res += max_heap[0][1] * freq[max_heap[0][1]]
            freq[nums[right - k]] -= 1
            freq[nums[right]] += 1
            # update max_heap if mod has changed
            while max_heap and freq[max_heap[0][1]] != -max_heap[0][0]:
                e = heappop(max_heap)[1]
                if freq[e]:
                    heappush(max_heap, (-freq[e], e))
            heappush(max_heap, (-freq[nums[right]], nums[right]))
        return res + max_heap[0][1] * freq[max_heap[0][1]]