class Solution {
public:
    long long countEvenlyGoodIntegers(long long l, long long r) {
        char digits[16];
        long long res{0};
        auto [ptr, ec] = to_chars(digits, end(digits), r);
        memset(_memo, -1, sizeof(_memo));
        res += count(std::string_view(digits, ptr), 0, true, true);
        memset(_memo, -1, sizeof(_memo));
        ptr = to_chars(digits, end(digits), l - 1).ptr;
        res -= count(std::string_view(digits, ptr), 0, true, true);
        return res;
    }
private:
    long long _memo[16][2][2];
	long long count(std::string_view digits, int idx, bool at_limit, bool is_even) {
		if (idx == digits.size()) {
			return is_even;
		}
        if (_memo[idx][at_limit][is_even] != -1) {
            return _memo[idx][at_limit][is_even];
        }
		long long res{0};
		for (int i = 0, end_digit = at_limit ? digits[idx] - '0' : 9; i <= end_digit; ++i) {
			long long next_count = count(digits, idx + 1, at_limit & (i == end_digit), i % 2 ? is_even : !is_even);
			res += next_count;
		}
		return _memo[idx][at_limit][is_even] = res;
	}
};