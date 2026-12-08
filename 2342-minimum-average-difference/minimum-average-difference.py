import sys

class Solution(object):
    def minimumAverageDifference(self, nums):
        ps = 0
        ss = sum(nums)

        n = len(nums)
        minavg = sys.maxsize
        ans = 0

        for i in range(n):
            ps += nums[i]
            ss -= nums[i]

            left = ps // (i + 1)

            if i == n - 1:
                right = 0
            else:
                right = ss // (n - i - 1)

            diff = abs(left - right)

            if diff < minavg:
                minavg = diff
                ans = i

        return ans