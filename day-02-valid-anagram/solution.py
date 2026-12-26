"""LeetCode 242. Valid Anagram

Given two strings s and t, return True if t is an anagram of s.
Approach: frequency counting with a hash map (Counter).
Time: O(n), Space: O(1) for lowercase English letters (at most 26 keys).
"""
from collections import Counter


def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False
    return Counter(s) == Counter(t)


if __name__ == "__main__":
    tests = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("", "", True),
        ("a", "ab", False),
        ("listen", "silent", True),
    ]
    for s, t, expected in tests:
        result = is_anagram(s, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"{status}: is_anagram({s!r}, {t!r}) = {result} (expected {expected})")
