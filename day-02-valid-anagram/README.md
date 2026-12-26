# Day 2 — Valid Anagram (LeetCode 242)

**Pattern:** Strings / hash-map frequency counting

## Problem
Given two strings `s` and `t`, return `true` if `t` is an anagram of `s`, and `false` otherwise.

## Approach
1. If lengths differ, they cannot be anagrams.
2. Count character frequencies in both strings.
3. Equal frequency maps means every letter appears the same number of times.

## Complexity
- Time: O(n)
- Space: O(1) for lowercase English letters (max 26 keys)

## Solution
See `solution.py` (Python).
