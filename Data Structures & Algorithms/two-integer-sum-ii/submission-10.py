class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l = 0
        r = len(numbers) - 1

        while l <= r:
            m = (l + r) // 2

            if numbers[m] < target:
                l = m + 1
            elif numbers[m] > target:
                r = m - 1
            else:
                return [l-1,r-1]
        return -1