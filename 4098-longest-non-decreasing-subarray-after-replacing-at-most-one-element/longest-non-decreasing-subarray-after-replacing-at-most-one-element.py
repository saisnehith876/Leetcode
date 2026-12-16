class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return 1

        #left[i]: longest non-decreasing run ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: longest non-decreasing run starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = 1
        for i in range(n):
        # Case 1: replace nums[i] to extend the left run
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

        # Case 2: replace nums[i] to extend the right run
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

        # Case 3: replace nums[i] to bridge both runs
            if 0 < i < n - 1 and nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])

        return ans

    
    
        