class Solution:
    def can(self, piles, k, h):
        hours = 0

        for pile in piles:
            hours += ceil(pile / k)
        return hours <= h

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        left, right = 1, max(piles)

        while left <= right:
            mid = left + (right - left) // 2

            if self.can(piles, mid, h):
                right = mid - 1
            else:
                left = mid + 1
        return left
