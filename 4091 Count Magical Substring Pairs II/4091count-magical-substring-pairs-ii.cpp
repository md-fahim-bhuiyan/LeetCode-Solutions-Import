using ll = long long;

class Solution {
public:
    long long countMagicalPairs(string s) {
        int n = s.size();
        // rc[j][c] stores the number of substrings starting at 'j' with 'c' distinct chars
        vector<vector<int>> rc(n, vector<int>(27, 0));
        
        // fp: earliest position of each character looking right (initialized to n)
        // lp: most recent position of each character looking left (initialized to -1)
        vector<int> fp(26, n), lp(26, -1);

        // Pass 1: Precompute right substring counts starting at each index j
        for (int j = n - 1; j >= 0; j--) {
            fp[s[j] - 'a'] = j;
            auto p = fp;
            sort(p.begin(), p.end());
            
            for (int d = 0; d < 26 && p[d] < n; d++) {
                rc[j][d + 1] = (d + 1 < 26 ? p[d + 1] : n) - p[d];
            }
        }

        ll ans = 0;
        // Pass 2: Fix split point j (s1 ends at j, s2 starts at j + 1)
        for (int j = 0; j < n - 1; j++) {
            lp[s[j] - 'a'] = j;
            auto p = lp;
            sort(p.rbegin(), p.rend());
            
            for (int d = 0; d < 26 && p[d] > -1; d++) {
                ans += 1LL * (p[d] - (d + 1 < 26 ? p[d + 1] : -1)) * rc[j + 1][d + 1];
            }
        }

        return ans;
    }
};