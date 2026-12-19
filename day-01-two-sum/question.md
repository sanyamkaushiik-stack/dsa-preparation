# Day 1 — Two Sum

**Date:** 2026-12-18  
**Pattern:** Hash map  
**Language:** JavaScript  
**Status:** Attempting

## Problem

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to `target`.

You may assume that each input has exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

## Examples

```text
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
Explanation: nums[0] + nums[1] = 2 + 7 = 9

Input:  nums = [3, 2, 4], target = 6
Output: [1, 2]

Input:  nums = [3, 3], target = 6
Output: [0, 1]
```

## Constraints

- `2 <= nums.length <= 10^4`
- `-10^9 <= nums[i] <= 10^9`
- `-10^9 <= target <= 10^9`
- Only one valid answer exists.

## Goal

- First try it on your own (target: 25 minutes).
- Aim for better than the brute-force O(n^2) double loop.
- Hint if stuck: for each number, the value you need is `target - nums[i]`. A hash map can tell you in O(1) whether you have already seen that value, and at which index.

## My attempt

Paste the attempted solution in `solution.js` in this folder, then get it reviewed before marking Day 1 complete in the README.
