class Solution:
    def minOperations(self, s1: str, s2: str) -> int:
        n = len(s1)
        INF = 10**9

        dp = [INF, INF]
        dp[int(s1[0])] = 0

        for i in range(n - 1):
            new_dp = [INF, INF]

            for bit in range(2):
                if dp[bit] == INF:
                    continue

                if not (bit == 1 and s2[i] == '0'):
                    cost = dp[bit]

                    if bit == 0 and s2[i] == '1':
                        cost += 1

                    next_bit = int(s1[i + 1])
                    new_dp[next_bit] = min(new_dp[next_bit], cost)

                cost = dp[bit] + 1

                if bit == 0:
                    cost += 1

                if s1[i + 1] == '0':
                    cost += 1

                if s2[i] == '1':
                    cost += 1

                new_dp[0] = min(new_dp[0], cost)

            dp = new_dp

        answer = INF

        for bit in range(2):
            if bit == 1 and s2[-1] == '0':
                continue

            cost = dp[bit]

            if bit == 0 and s2[-1] == '1':
                cost += 1

            answer = min(answer, cost)

        return -1 if answer == INF else answer