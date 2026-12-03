class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        left, right, lower_bound = 0, len(nums) - 1, -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] >= target:
                lower_bound = mid
                right = mid - 1
            else:
                left = mid + 1

        if lower_bound == -1 or nums[lower_bound] != target:
            return [-1, -1]
        
        left, right, upper_bound = 0, len(nums) - 1, -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] > target:
                upper_bound = mid
                right = mid - 1
            else:
                left = mid + 1

        if upper_bound == -1:
            upper_bound = len(nums)

        return [lower_bound, upper_bound - 1]
        
