class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) - 1

        while l < r:
            m = (l + r) // 2
            if nums[r] < nums[l]:
                if nums[r] < nums[m]:
                    l = m + 1
                else:
                    r = m
            elif nums[l] < nums[r]:
                if nums[l] < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
        return nums[l]

        