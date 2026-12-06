class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        l = 0
        max_repeat = 0
        sub = defaultdict(int)
        for r, c in enumerate(s):
            sub[c] += 1
            max_repeat = max(max_repeat, sub[c])
            while r - l + 1 - max_repeat > k:
                sub[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
