class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen_count = defaultdict(int)
        l = 0
        max_count = 0
        max_len = 0
        for r in range(len(s)):
            count = seen_count[s[r]] +1
            seen_count[s[r]] = count

            max_count = max(count, max_count)
            while r -l +1 - max_count > k:
                seen_count[s[l]] -=1
                l+=1
            max_len = max(max_len, r -l +1)
        return max_len
