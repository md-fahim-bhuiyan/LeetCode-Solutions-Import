class Solution:
    def sortArray(self, nums):
        n = len(nums)

        # heapify (build max heap)
        def heapify(i, size):
            while True:
                left = 2*i + 1
                right = 2*i + 2
                largest = i

                if left < size and nums[left] > nums[largest]:
                    largest = left
                if right < size and nums[right] > nums[largest]:
                    largest = right

                if largest == i:
                    return

                nums[i], nums[largest] = nums[largest], nums[i]
                i = largest

        # build the heap
        for i in range(n//2 - 1, -1, -1):
            heapify(i, n)

        # extract elements
        for end in range(n - 1, 0, -1):
            nums[0], nums[end] = nums[end], nums[0]
            heapify(0, end)

        return nums
