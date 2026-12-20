class Solution {
    const int MOD = 1e9 + 7;
    long long powMOD(const int& p, int pow){
        if (pow == 0){
            return 1;
        }

        long long half = powMOD(p, pow >> 1);
        long long ans = (half * half) % MOD;
        return pow & 1 ? ans * p % MOD : ans;
    }

public:
    vector<int> powerUpdate(vector<int>& nums, int p, vector<vector<int>>& queries) {
        vector<int> ans;
        multiset<int> mst(nums.begin(), nums.end());
        auto it = mst.end();
        int prevK = 0;
        
        for (const auto& q : queries){
            mst.insert(q[0]);
            int currK = q[1];

            if (prevK && q[0] >= *it) {
                ++prevK;
            }                
            it = prev(it, currK - prevK);

            p = powMOD(p, *it);
            ans.push_back(p);
            prevK = currK;
        }

        return ans;
    }
};