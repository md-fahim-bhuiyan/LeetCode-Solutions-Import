class Solution:
    def countKProducts(self, k: int, l: int, r: int) -> int:
        minimum = 1
        for factor in range(2, k + 1):
            minimum *= factor
            if minimum > r:
                return 0

        l = max(l, minimum)
        marked = bytearray(r - l + 1)

        def dfs(product: int, start: int, remaining: int) -> None:
            if remaining == 1:
                factor = max(start, (l + product - 1) // product)
                first = product * factor
                if first <= r:
                    count = (r - first) // product + 1
                    marked[first - l::product] = b'\x01' * count
                return

            smallest = product
            for factor in range(start, start + remaining):
                smallest *= factor

            candidate = start
            while smallest <= r:
                dfs(product * candidate, candidate + 1, remaining - 1)
                smallest = smallest // candidate * (candidate + remaining)
                candidate += 1

        dfs(1, 2, k - 1)
        return sum(marked)