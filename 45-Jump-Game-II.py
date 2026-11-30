class Solution:
    def jump(self, nums: list[int]) -> int:
        max_reach = 0
        jumps = 0
        current_end = 0

        for i in range(len(nums) - 1):
            max_reach = max(max_reach, i + nums[i])
            if i == current_end:
                jumps += 1
                current_end = max_reach
        return jumps
