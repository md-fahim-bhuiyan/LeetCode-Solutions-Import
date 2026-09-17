import math

class Solution:
    def minSumOfLengths(self, arr: list[int], target: int) -> int:
        ans = math.inf
        leftLength = math.inf
        prefix = 0
        prefixToIndex = {0: -1}

        for i, num in enumerate(arr):
            prefix += num
            prefixToIndex[prefix] = i

        prefix = 0

        for i, num in enumerate(arr):
            prefix += num
            
            # Check for target ending at i
            if prefix - target in prefixToIndex:
                leftLength = min(leftLength, i - prefixToIndex[prefix - target])
                
            # If we found a valid left subarray and there is a valid right subarray starting after i
            if leftLength < math.inf:
                if prefix + target in prefixToIndex:
                    ans = min(ans, leftLength + prefixToIndex[prefix + target] - i)

        return ans if ans != math.inf else -1


if __name__ == "__main__":
    sol = Solution()
    print(sol.minSumOfLengths([3, 2, 2, 4, 3], 3))  # Expected output: 2