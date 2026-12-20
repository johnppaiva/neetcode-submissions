class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        l = 0
        r = len(numbers) - 1

        while l <= r:
            cur = numbers[l] + numbers[r]
            m = (l + r) // 2
            
            if cur == target:
                return [l+1,r+1]
            elif cur < target:
                l = m + 1
            else:
                r = m 
            
        