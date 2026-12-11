class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_map = {}

        for i, num in enumerate(nums):
            complement = target - num

            if complement in nums_map:
                return [i, nums_map[complement]]

            nums_map[num] = i
        return [-1, -1]
