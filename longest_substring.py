""" Q2. Longest Substring Without Repeating Characters (Medium) Given a string s, find the length of the longest contiguous substring that contains no duplicate characters. Constraints: 0 ≤ s.length ≤ 105, ASCII characters Example: s = "abcabcbb" → Output: 3 (substring "abc" ) Expected Complexity: O(n) time """
class Solution:
    def lenofLongSubstring(self, s):
        after = {}          # char -> index just past its last use
        left   =   best = 0
        for right, ch in enumerate(s):
            if after.get(ch, 0) > left:
                left = after[ch]
            after[ch] = right + 1
            if right -  left + 1 > best:
                best = right - left + 1
        return best
