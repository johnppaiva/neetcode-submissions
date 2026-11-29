class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        max_length = 0
        index_dict = dict()
        while r < len(s):
            if index_dict and s[r] in index_dict:
                l = max(l,index_dict[s[r]] + 1)
            index_dict[s[r]] = r
         
            cur_length = r - l + 1
            max_length = max(max_length,cur_length)
            r += 1
        return max_length