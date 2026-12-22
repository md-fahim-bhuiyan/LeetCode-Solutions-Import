class Solution {
public:
    int equalDigitFrequency(string s) {
        unordered_set<string> uniqueSubstrings;
        for (int i = 0; i < s.length(); ++i) {
            vector<int> freq(10, 0);
            for (int j = i; j < s.length(); ++j) {
                freq[s[j] - '0']++;
                int count = freq[s[i] - '0'];
                bool valid = true;
                for (int k = 0; k < 10; ++k) {
                    if (freq[k] != 0 && freq[k] != count) {
                        valid = false;
                        break;
                    }
                }
                if (valid) uniqueSubstrings.insert(s.substr(i, j - i + 1));
            }
        }
        return uniqueSubstrings.size();
    }
};