class Solution:
    def colorTheGrid(self, m: int, n: int) -> int:
        MOD = 10**9 + 7
        
        # Map integer mask to list of colors
        def mask_to_colors(mask):
            colors = []
            for i in range(m):
                colors.append(mask % 4)
                mask //= 4
            return colors
        
        # Check if column coloring is valid (no vertical same colors)
        def is_valid_col(colors):
            for i in range(1, m):
                if colors[i] == colors[i-1]:
                    return False
            return True
        
        # Generate all valid column masks
        valid_cols = []
        for mask in range(4**m):
            colors = mask_to_colors(mask)
            if all(c != 0 for c in colors) and is_valid_col(colors):
                valid_cols.append(mask)
        
        # Precompute compatible next columns
        compatible = {mask: [] for mask in valid_cols}
        for mask1 in valid_cols:
            colors1 = mask_to_colors(mask1)
            for mask2 in valid_cols:
                colors2 = mask_to_colors(mask2)
                if all(colors1[i] != colors2[i] for i in range(m)):
                    compatible[mask1].append(mask2)
        
        # DP: last column -> ways
        dp = {mask: 1 for mask in valid_cols}
        for _ in range(n-1):
            dp2 = {}
            for mask in dp:
                for nxt in compatible[mask]:
                    dp2[nxt] = (dp2.get(nxt, 0) + dp[mask]) % MOD
            dp = dp2
        
        return sum(dp.values()) % MOD
