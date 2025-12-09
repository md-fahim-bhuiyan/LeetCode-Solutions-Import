class Solution:
    def validMountainArray(self, arr):
        n = len(arr)
        if n < 3:
            return False

        i = 1

        # climb up
        while i < n and arr[i] > arr[i - 1]:
            i += 1

        # peak can't be first or last
        if i == 1 or i == n:
            return False

        # go down
        while i < n and arr[i] < arr[i - 1]:
            i += 1

        return i == n
