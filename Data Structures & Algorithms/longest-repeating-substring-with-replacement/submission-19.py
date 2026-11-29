class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        mostFreq = 0
        freq = defaultdict(int)
        res = 0

        l = 0
        for r, c in enumerate(s):
            freq[c] += 1
            mostFreq = max(mostFreq, freq[c])
            while (r - l + 1) - mostFreq > k:
                freq[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
