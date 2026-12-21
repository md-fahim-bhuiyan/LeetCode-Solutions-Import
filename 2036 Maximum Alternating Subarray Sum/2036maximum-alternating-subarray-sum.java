class Solution {
    public long maximumAlternatingSubarraySum(int[] nums) {
        long[] plus = new long[nums.length];  // add from nums[0]
        long[] minus = new long[nums.length];  // add from nums[1]
        plus[0] = nums[0];
        
        long ans = nums[0];
        for (int i = 1; i < nums.length; i++) {
            if (i % 2 == 1) {
                plus[i] = plus[i - 1] - nums[i];
                minus[i] = Math.max(minus[i - 1] + nums[i], nums[i]);
            } else {
                plus[i] = Math.max(plus[i - 1] + nums[i], nums[i]);
                minus[i] = minus[i - 1] - nums[i];
            }
            ans = Math.max(Math.max(plus[i], minus[i]), ans);
        }
        return ans;
    }
}