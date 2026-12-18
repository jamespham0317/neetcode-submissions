class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = max(nums)
        curMin = curMax = 1

        for n in nums:
            curMax, curMin = max(n * curMax, n * curMin, n),  min(n * curMax, n * curMin, n)
            res = max(res, curMax)

        return res