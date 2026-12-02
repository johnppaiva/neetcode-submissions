class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l = 1
        r = max(piles)
        rate = 0
        while l <= r:
            m = l + (r - l) // 2
            hours = 0
            for p in piles: # calculate how long to eat with eating rate
                hours += math.ceil(p / m)

            if hours <= h:
                rate = m
                r = m - 1
            else:
                l = m + 1
        return rate