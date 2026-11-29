class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)

        length = 0
        res = 0
        for num in numSet:
            if num - 1 in numSet:
                continue
            while num + length in numSet:
                length += 1
            print(length)
            res = max(res,length)
        return length