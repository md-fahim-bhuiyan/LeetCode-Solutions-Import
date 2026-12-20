class Solution {
public:
    string lexSmallest(string s) {
        auto rev_s = s;
        reverse(begin(rev_s), end(rev_s));
        constexpr int base = 911382323;
        RollingHash s_rolling(base, s), rev_s_rolling(base, rev_s);
        TransformView res{0, false, s, rev_s, &s_rolling, &rev_s_rolling};
        string shortest_res;
        for (int i = 1; i < s.size(); ++i) {
            TransformView next_candidate(i, false, s, rev_s, &s_rolling, &rev_s_rolling);
            if (less_than(next_candidate, res)) {
                res = next_candidate;
            }
        }
        // cout << "res = " << res.get_word() << endl;
        for (int i = 0; i < s.size() - 1; ++i) {
            TransformView next_candidate(i, true, s, rev_s, &s_rolling, &rev_s_rolling);
            if (less_than(next_candidate, res)) {
                res = next_candidate;
            }
        }
        // cout << "res = " << res.get_word() << endl;
        return res.get_word();
    }
private:
    class RollingHash {
        public:
            using hash_type = std::pair<long long, long long>;
            RollingHash(int base, string_view word) : first_hashes(word.size() + 1), second_hashes(word.size() + 1), first_power_base(word.size() + 1, 1), second_power_base(word.size() + 1, 1) {
                for (int i = 0; i < word.size(); ++i) {
                    first_power_base[i + 1] = (first_power_base[i] * base) % kFirstMod;
                    second_power_base[i + 1] = (second_power_base[i] * base) % kSecondMod;
                    first_hashes[i + 1] = (first_hashes[i] * base + (word[i] - 'a')) % kFirstMod;
                    second_hashes[i + 1] = (second_hashes[i] * base + (word[i] - 'a')) % kSecondMod;
                }
            }
            hash_type get_hash(int left_idx, int right_idx) const {
                if (right_idx < left_idx) {
                    return {0, 0};
                }
                long long first_hash = (first_hashes[right_idx + 1] - (first_hashes[left_idx] * first_power_base[right_idx - left_idx + 1]) % kFirstMod + kFirstMod) % kFirstMod;
                long long second_hash = (second_hashes[right_idx + 1] - (second_hashes[left_idx] * second_power_base[right_idx - left_idx + 1]) % kSecondMod + kSecondMod) % kSecondMod;
                return {first_hash, second_hash};
            }
            hash_type concatnate(hash_type a, hash_type b, int len_b) const {
                long long first_hash = ((a.first * first_power_base[len_b]) % kFirstMod + b.first) % kFirstMod;
                long long second_hash = ((a.second * second_power_base[len_b]) % kSecondMod + b.second) % kSecondMod;
                return {first_hash, second_hash};
            }
        private:
            vector<long long> first_hashes, second_hashes, first_power_base, second_power_base;
            static constexpr int kFirstMod = 1000000007, kSecondMod = 1000000009;
    };
    class TransformView {
        public:
            using hash_type = std::pair<long long, long long>;
            TransformView(int rev_idx, bool is_rev, string_view s, string_view rev_s, RollingHash* s_rolling, RollingHash* rev_s_rolling) : _reverse_idx(rev_idx), _is_reverse(is_rev), _word(s), _rev_word(rev_s), _word_rolling_hash(s_rolling), _rev_word_rolling_hash(rev_s_rolling) {}

            char at(int idx) const {
                // s[0, k - 1] + s[n, k]
                if (_is_reverse) {
                    if (idx < _reverse_idx) {
                        return _word[idx];
                    }
                    else {
                        return _rev_word[idx - _reverse_idx];
                    }
                }
                // s[k, 0] + s[k + 1, n]
                else {
                    if (idx <= _reverse_idx) {
                        return _word[_reverse_idx - idx];
                    }
                    else {
                        return _word[idx];
                    }
                }
            }
            hash_type get_hash(int left_idx, int right_idx) const {
                // s[0, k - 1] + s[n, k]
                if (_is_reverse) {
                    if (right_idx < _reverse_idx) {
                        return _word_rolling_hash->get_hash(left_idx, right_idx);
                    }
                    else {
                        auto hash = _word_rolling_hash->get_hash(left_idx, _reverse_idx - 1);
                        auto rev_hash = get_reverse_hash(_reverse_idx, right_idx);
                        return _word_rolling_hash->concatnate(hash, rev_hash, right_idx - _reverse_idx + 1);
                    }
                }
                else {
                    // s[k, 0] + s[k + 1, right_idx]
                    if (right_idx <= _reverse_idx) {
                        return get_reverse_hash(left_idx, right_idx);
                    }
                    else {
                        auto rev_hash = get_reverse_hash(left_idx, _reverse_idx);
                        auto hash = _word_rolling_hash->get_hash(_reverse_idx + 1, right_idx);
                        return _rev_word_rolling_hash->concatnate(rev_hash, hash, right_idx - _reverse_idx);
                    }

                }
            }
            int size() const noexcept {
                return _word.size();
            }

            string get_word() const {
                string res;
                // s[0, k - 1] + s[n, k]
                if (_is_reverse) {
                    res = string(_word.substr(0, _reverse_idx));
                    res += string(_rev_word.substr(0, _word.size() - _reverse_idx));
                }
                else {
                    res = string(_word.substr(0, _reverse_idx + 1));
                    reverse(begin(res), end(res));
                    res += string(_word.substr(_reverse_idx + 1));
                }
                return res;
            }

        private:
            int _reverse_idx;
            bool _is_reverse;
            string_view _word, _rev_word;
            RollingHash* _word_rolling_hash, *_rev_word_rolling_hash;
            hash_type get_reverse_hash(int left_idx, int right_idx) const {
                if (_is_reverse) {
                    int updated_right_idx = right_idx - _reverse_idx;
                    int updated_left_idx = left_idx - _reverse_idx;
                    return _rev_word_rolling_hash->get_hash(updated_left_idx, updated_right_idx);
                }
                else {
                    int updated_right_idx = _reverse_idx - right_idx;
                    int updated_left_idx = _reverse_idx - left_idx;
                    return _rev_word_rolling_hash->get_hash(_word.size() - updated_left_idx - 1, _word.size() - updated_right_idx - 1);
                }
            }
    };
    bool less_than(const TransformView& a, const TransformView& b) const {
        // cout << a.get_word() << " vs " << b.get_word() << endl;
        int left_idx = 0, right_idx = a.size();
        while (left_idx < right_idx) {
            int mid = left_idx + (right_idx - left_idx) / 2;
            if (a.get_hash(0, mid) != b.get_hash(0, mid)) {
                right_idx = mid;
            }
            else {
                left_idx = mid + 1;
            }
        }
        if (right_idx == a.size()) {
            return false;
        }
        return a.at(right_idx) < b.at(right_idx);
    }
};