class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq_dict = {}

        l = 0
        length = 0
        for r in range(len(s)):

            freq_dict[s[r]] = 1 + freq_dict.get(s[r],0)

            if (r - l + 1) - max(freq_dict.values()) <= k:
                length = max(length, r - l + 1)
            else:
                freq_dict[s[l]] -= 1
                l += 1

        return length