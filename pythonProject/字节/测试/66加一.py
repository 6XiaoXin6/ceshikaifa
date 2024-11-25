from typing import List


class Solution:
    # 将list转换为int:每个元素转化成str再拼接再int
    # 将int作逢10进1
    # 再将int转换为数组
    def plusOne(self, digits: List[int]) -> List[int]:
        # return list(map(int, (str(int(''.join(list(map(str, digits)))) + 1))))
        return [int(i) for i in str(int(''.join([str(j) for j in digits])) + 1)]




# d=[1,2,3,4,5,6,7,8,9]
# ['1','2','3']
# '123'
# 123
# 123+1=124
# '124'
# ['1','2','4']
# [int(s) for s in str(int(''.join([str(i) for i in d]))+1)]