class Solution:
    def lexGreaterPermutation(self, s: str, target: str) -> str:
        cnt = [0] * 26

        for ch in s:
            cnt[ord(ch) - ord('a')] += 1

        ans = ""

        for i in range(len(target)):
            t = ord(target[i]) - ord('a')

            for c in range(t + 1, 26):
                if cnt[c] > 0:
                    cnt[c] -= 1

                    suffix = []
                    for x in range(26):
                        suffix.append(chr(x + ord('a')) * cnt[x])

                    candidate = target[:i] + chr(c + ord('a')) + ''.join(suffix)

                    if not ans or candidate < ans:
                        ans = candidate

                    cnt[c] += 1

            if cnt[t] == 0:
                break

            cnt[t] -= 1

        return ans