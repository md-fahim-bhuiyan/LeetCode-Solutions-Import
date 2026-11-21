from typing import List


class Solution:
    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)
        orig_children: List[List[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            orig_children[parent[node]].append(node)

        new_parent = parent[:]
        last_seen = [-1] * 26

        # Iterative DFS to find new parents using original ancestors.
        # State tuple: (node, entering_flag, prev_char_ancestor)
        stack: List[tuple[int, bool, int]] = [(0, True, -1)]
        while stack:
            node, entering, prev_anc = stack.pop()
            c = ord(s[node]) - ord("a")
            if entering:
                if node != 0 and last_seen[c] != -1:
                    new_parent[node] = last_seen[c]
                prev = last_seen[c]
                last_seen[c] = node
                stack.append((node, False, prev))
                for child in reversed(orig_children[node]):
                    stack.append((child, True, -1))
            else:
                last_seen[c] = prev_anc

        # Build the updated tree and compute subtree sizes bottom-up.
        new_children: List[List[int]] = [[] for _ in range(n)]
        for node in range(1, n):
            new_children[new_parent[node]].append(node)

        answer = [1] * n
        post_order: List[tuple[int, bool]] = [(0, False)]
        while post_order:
            node, visited = post_order.pop()
            if not visited:
                post_order.append((node, True))
                for child in new_children[node]:
                    post_order.append((child, False))
            else:
                total = 1
                for child in new_children[node]:
                    total += answer[child]
                answer[node] = total

        return answer