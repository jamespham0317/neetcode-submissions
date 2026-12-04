class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def canSplit(largest):
            subarray = 0
            currSum = 0

            for n in nums:
                currSum += n
                if currSum > largest:
                    subarray += 1
                    currSum = n
            return subarray + 1 <= k

        l, r = max(nums), sum(nums)
        res = r

        while l <= r:
            m = l + (r - l) // 2

            if canSplit(m):
                res = m
                r = m - 1
            else:
                l = m + 1

        return res