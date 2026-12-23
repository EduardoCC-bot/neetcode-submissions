class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "": return 0
        window = set()
        res = l = r = 0
        while l <= r and r < len(s):
            while l < r  and s[r] in window:
                window.remove(s[l])
                l += 1
            window.add(s[r])
            res = max(res, r - l + 1)
            r += 1
        return res