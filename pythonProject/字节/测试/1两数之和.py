from typing import List

# a=terget-遍历每个元素
# # a满足两条件:a in nums 和 nums.index(a)!=i

class Solution:
    # def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(len(nums)):
        #     for j in range(i+1,len(nums)):
        #         if nums[i]+nums[j]==target:
        #             return i,j

        # for i in range(len(nums)):
        #     k = nums[i]
        #     a = target - k
        #     if a in nums and nums.index(a) != i:
        #         j = nums.index(a)
        #         return i, j
# class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i, x in enumerate(nums):  # x=nums[i]
            for j in range(i + 1, len(nums)):  # 枚举 i 右边的 j
                if x + nums[j] == target:  # 满足要求
                    return [i, j]  # 返回两个数的下标
        # 这里无需 return，因为题目保证有解

# 迭代轮数
# 迭代数
# 核心代码
# 返回