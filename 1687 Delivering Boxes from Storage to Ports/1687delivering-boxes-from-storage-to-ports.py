from collections import deque

class Solution:
    def boxDelivering(self, boxes, portsCount, maxBoxes, maxWeight):
        n = len(boxes)
        ports = [p for p, _ in boxes]
        weights = [w for _, w in boxes]

        prefix_w = [0] * (n + 1)
        for i in range(n):
            prefix_w[i + 1] = prefix_w[i] + weights[i]

        port_changes = [0] * n
        for i in range(1, n):
            port_changes[i] = port_changes[i - 1] + (1 if ports[i] != ports[i - 1] else 0)

        dp = [0] * (n + 1)
        dq = deque([0])

        for i in range(1, n + 1):
            while dq and (i - dq[0] > maxBoxes or prefix_w[i] - prefix_w[dq[0]] > maxWeight):
                dq.popleft()
            j = dq[0]
            dp[i] = dp[j] + (port_changes[i - 1] - (port_changes[j] if j < n else 0)) + 2
            if i < n:
                while dq and (dp[dq[-1]] - port_changes[dq[-1]] >= dp[i] - port_changes[i]):
                    dq.pop()
                dq.append(i)

        return dp[n]
