<h2><a href="https://leetcode.com/problems/maximum-length-of-stable-subarray-after-one-swap">4397. Maximum Length of Stable Subarray After One Swap</a></h2><h3>Hard</h3><hr><p>You are given an integer array <code>nums</code>.</p>

<p>You may perform <strong>at most one</strong> operation:</p>

<ul>
	<li>Choose two <strong>distinct</strong> indices <code>i</code> and <code>j</code>, and swap <code>nums[i]</code> with <code>nums[j]</code>.</li>
</ul>

<p>A <span data-keyword="subarray-nonempty"><strong>subarray</strong></span> is called <strong>stable</strong> if the <strong>absolute difference</strong> between every pair of <strong>adjacent</strong> elements in it is <strong>at most</strong> 1.</p>

<p>Return the <strong>maximum</strong> possible length of a <strong>stable subarray</strong> of <code>nums</code> after performing <strong>at most</strong> one swap.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [1,9,2,3]</span></p>

<p><strong>Output:</strong> <span class="example-io">3</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Swap <code>nums[0] = 1</code> with <code>nums[1] = 9</code>, resulting in <code>[9, 1, 2, 3]</code>.</li>
	<li>The subarray <code>[1, 2, 3]</code> is stable and has length 3, which is the maximum possible.</li>
</ul>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [4,2,5,7]</span></p>

<p><strong>Output:</strong> <span class="example-io">2</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Swap <code>nums[0] = 4</code> with <code>nums[1] = 2</code>, resulting in <code>[2, 4, 5, 7]</code>.</li>
	<li>The subarray <code>[4, 5]</code> is stable and has length 2, which is the maximum possible.</li>
</ul>
</div>

<p><strong class="example">Example 3:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">nums = [3,6,8]</span></p>

<p><strong>Output:</strong> <span class="example-io">1</span></p>

<p><strong>Explanation:</strong></p>

<ul>
	<li>Every pair of values differs by more than 1, so the maximum length of a stable subarray is 1.</li>
</ul>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= nums.length &lt;= 10<sup>5</sup></code></li>
	<li><code>-10<sup>9</sup> &lt;= nums[i] &lt;= 10<sup>9</sup></code></li>
</ul>
