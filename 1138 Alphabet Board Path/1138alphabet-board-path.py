class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        pos = {c: (i // 5, i % 5) for i, c in enumerate("abcdefghijklmnopqrstuvwxyz")}
        r, c = 0, 0
        res = []
        
        for ch in target:
            nr, nc = pos[ch]
            # Special handling for 'z' to avoid invalid moves
            if ch == 'z':
                # Move horizontally first, then vertically
                res.append('L' * (c - nc) if c > nc else 'R' * (nc - c))
                res.append('D' * (nr - r))
            else:
                # Move vertically first, then horizontally
                res.append('U' * (r - nr) if r > nr else 'D' * (nr - r))
                res.append('L' * (c - nc) if c > nc else 'R' * (nc - c))
            res.append('!')
            r, c = nr, nc
        
        return ''.join(res)
