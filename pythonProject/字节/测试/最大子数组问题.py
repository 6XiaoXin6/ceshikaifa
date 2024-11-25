from typing import List


# a=b=1
#
# print(a)
# print(b)
# 2赋值for2max


class Solution:
    def maxSubArraySum(self, nums: List[int]) -> int:
        n = len(nums)
        a = max_sum = nums[0]
        for i in range(1, n):
            a = max(a + nums[i], nums[i])
            max_sum = max(a, max_sum)

        return max_sum
