class Solution:
    def lexPalindromicPermutation(self, s: str, target: str) -> str:
        from collections import Counter

        n = len(s)
        cnt = Counter(s)

        odd = [c for c in cnt if cnt[c] % 2]
        if len(odd) > 1:
            return ""

        half = []
        for c in sorted(cnt):
            half.extend([c] * (cnt[c] // 2))

        m = len(half)
        mid = odd[0] if odd else ""

        def compare_with_target(left):
            for i in range(m):
                if left[i] != target[i]:
                    return 1 if left[i] > target[i] else -1

            if n % 2:
                if mid != target[m]:
                    return 1 if mid > target[m] else -1

            for i in range(m - 1, -1, -1):
                pos = n - 1 - i
                if left[i] != target[pos]:
                    return 1 if left[i] > target[pos] else -1

            return 0

        left = []
        remaining = Counter(half)

        for i in range(m):
            c = target[i]

            if remaining[c] > 0:
                remaining[c] -= 1
                left.append(c)
                continue

            bigger = None
            for x in sorted(remaining):
                if remaining[x] > 0 and x > c:
                    bigger = x
                    break

            if bigger is not None:
                left.append(bigger)
                remaining[bigger] -= 1

                rest = []
                for x in sorted(remaining):
                    rest.extend([x] * remaining[x])

                left.extend(rest)

                ans = ''.join(left) + mid + ''.join(reversed(left))

                if ans > target:
                    return ans

            break

        if len(left) == m:
            ans = ''.join(left) + mid + ''.join(reversed(left))
            if ans > target:
                return ans

        need = Counter(half)
        prefix = []

        for i in range(m):
            t = target[i]

            if need[t] > 0:
                need[t] -= 1
                prefix.append(t)
                continue

            candidate = None
            for c in sorted(need):
                if need[c] > 0 and c > t:
                    candidate = c
                    break

            if candidate is not None:
                prefix.append(candidate)
                need[candidate] -= 1

                rest = []
                for c in sorted(need):
                    rest.extend([c] * need[c])

                left2 = prefix + rest
                ans = ''.join(left2) + mid + ''.join(reversed(left2))

                if ans > target:
                    return ans

            break

        need = Counter(half)
        prefix = []

        for i in range(m):
            t = target[i]

            if need[t] > 0:
                need[t] -= 1
                prefix.append(t)
            else:
                break

        for pos in range(len(prefix) - 1, -1, -1):
            used = Counter(prefix[:pos])
            remaining = Counter(half)

            for c, k in used.items():
                remaining[c] -= k

            for c in sorted(remaining):
                if c > target[pos] and remaining[c] > 0:
                    remaining[c] -= 1

                    left2 = prefix[:pos] + [c]

                    for x in sorted(remaining):
                        left2.extend([x] * remaining[x])

                    ans = ''.join(left2) + mid + ''.join(reversed(left2))

                    if ans > target:
                        return ans

        return ""