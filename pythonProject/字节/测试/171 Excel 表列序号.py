from functools import reduce


class Solution:
    def titleToNumber(self, columnTitle: str) -> int:
        # 按顺序把字符转换为对应的base:'ABC'=> [1,2,3]
        # 利用reduce进行累积实现进制转换
        return reduce(lambda x, y: x * 26 + y, [ord(c) - 64 for c in columnTitle])



