class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0

        freq = defaultdict(int)
        maxFreq = 0
        res = 0
        for r, c in enumerate(s):
            freq[c] += 1
            maxFreq = max(freq[c], maxFreq)

            while r - l + 1 - maxFreq > k:
                freq[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
