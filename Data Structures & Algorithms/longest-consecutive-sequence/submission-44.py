class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)


        for num in numSet:
            length = 0
            if num - 1 in numSet:
                continue
            while num + length in numSet:
                length += 1
        return length