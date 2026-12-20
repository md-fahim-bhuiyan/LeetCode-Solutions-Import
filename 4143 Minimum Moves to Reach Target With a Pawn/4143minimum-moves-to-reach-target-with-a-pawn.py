from collections import deque


class Solution:
    def minMoves(self, start: list[int], target: list[int]) -> int:
        sr, sc = start
        tr, tc = target

        if (sr, sc) == (tr, tc):
            return 0

        ans = float("inf")

        # Option 1: Pawn moves straight to target without promotion
        if sc == tc and tr > sr:
            if sr == 2 and tr >= 4:
                ans = min(ans, tr - 3)
            else:
                ans = min(ans, tr - sr)

        # Moves needed for the pawn to reach (8, sc)
        if sr == 8:
            pawn_moves = 0
        elif sr == 2:
            pawn_moves = 5  # [2, sc] -> [4, sc] -> [5, sc] -> [6, sc] -> [7, sc] -> [8, sc]
        else:
            pawn_moves = 8 - sr

        def rook_moves(r1: int, c1: int, r2: int, c2: int) -> int:
            if (r1, c1) == (r2, c2):
                return 0
            if r1 == r2 or c1 == c2:
                return 1
            return 2

        def bishop_moves(r1: int, c1: int, r2: int, c2: int) -> int:
            if (r1, c1) == (r2, c2):
                return 0
            if abs(r1 - r2) == abs(c1 - c2):
                return 1
            if (r1 + c1) % 2 == (r2 + c2) % 2:
                return 2
            return float("inf")

        def knight_moves(r1: int, c1: int, r2: int, c2: int) -> int:
            if (r1, c1) == (r2, c2):
                return 0
            deltas = [
                (-2, -1), (-2, 1), (-1, -2), (-1, 2),
                (1, -2), (1, 2), (2, -1), (2, 1),
            ]
            visited = {(r1, c1)}
            q = deque([(r1, c1, 0)])
            while q:
                r, c, dist = q.popleft()
                for dr, dc in deltas:
                    nr, nc = r + dr, c + dc
                    if 1 <= nr <= 8 and 1 <= nc <= 8 and (nr, nc) not in visited:
                        if (nr, nc) == (r2, c2):
                            return dist + 1
                        visited.add((nr, nc))
                        q.append((nr, nc, dist + 1))
            return float("inf")

        r_m = rook_moves(8, sc, tr, tc)
        b_m = bishop_moves(8, sc, tr, tc)
        q_m = min(r_m, b_m)
        k_m = knight_moves(8, sc, tr, tc)

        piece_moves = min(r_m, b_m, q_m, k_m)
        ans = min(ans, pawn_moves + piece_moves)

        return int(ans)
