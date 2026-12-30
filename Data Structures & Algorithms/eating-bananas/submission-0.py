class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def eatingHours(piles, k):
            counter = 0
            for pile in piles:
                counter += math.ceil(pile / k)
            return counter

        left = 1
        right = max(piles)
        res = right
        while left <= right:
            k = (left + right) // 2
            if eatingHours(piles, k) > h:
                left = k + 1
            else:
                res = k
                right = k - 1
        return res