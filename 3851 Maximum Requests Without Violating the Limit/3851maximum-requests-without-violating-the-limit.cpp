class Solution {
public:
    int maxRequests(vector<vector<int>>& requests, int k, int window) {
        //Sliding Window + Sorting, T-O(nlogn), S-O(n)
        std::sort(requests.begin(), requests.end(), [](std::vector<int> &a, std::vector<int> &b) {
            if(a[0] == b[0]) return a[1] < b[1];
            return a[0] < b[0];
        });
        int n = requests.size(), served = 0;
        for(int i=0; i<n;) {
            int start = i;
            std::deque<int> accepted;
            while(i < n && requests[i][0] == requests[start][0]) {
                while(!accepted.empty() && requests[i][1] - accepted.front() > window)
                    accepted.pop_front();

                if(accepted.size() < k) {
                    accepted.push_back(requests[i][1]);
                    ++served;
                }
                ++i;
            }
        }
        return served;
    }
};