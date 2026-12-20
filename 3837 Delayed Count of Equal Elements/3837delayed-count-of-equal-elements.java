class Solution {
    public int[] delayedCount(int[] nums, int k) {
        Map<Integer, Integer> freq = new HashMap<>();

        int[] ans = new int[nums.length];
        for(int i = nums.length - 2 - k; i >= 0; i--) {
            freq.merge(nums[i + k + 1], 1, Integer::sum);
            ans[i] = freq.getOrDefault(nums[i], 0);
        }
        return ans;
    }
}