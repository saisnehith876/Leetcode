class Solution:
    def jump(self, nums: list[int]) -> int:
        jumps = 0
        curEnd = 0       # the farthest index reachable with 'jumps' jumps
        farthest = 0     # the farthest index reachable with 'jumps + 1' jumps

        for i in range(len(nums) - 1):          # no need to jump from the last index
            farthest = max(farthest, i + nums[i])
            if i == curEnd:                     # end of the current level
                jumps += 1
                curEnd = farthest
        return jumps