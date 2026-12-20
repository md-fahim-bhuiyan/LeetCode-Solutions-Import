class Solution {
public:
    int maximumTeamSize(vector<int>& startTime, vector<int>& endTime) {
        int ans =0;
        vector<int> starts = startTime;
        vector<int> ends = endTime;
        sort(starts.begin(), starts.end());
        sort(ends.begin(), ends.end());

        for(int i=0;i<endTime.size();i++){
            int valid_ends = upper_bound(starts.begin(), starts.end(), endTime[i])-starts.begin();
            int valid_start = upper_bound(ends.begin(), ends.end(), startTime[i]-1)-ends.begin();

            ans = max(valid_ends-valid_start, ans); 
        }

        // 3 5 20 25
        // 5 25 29 31


        // 3------5
        //                      25---25
        //        5-------------------------29
        //                 20----------------------31
        return ans;
    }
};

// 4 16
// 11 16