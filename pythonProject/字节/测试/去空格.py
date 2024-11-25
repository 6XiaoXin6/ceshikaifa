# 去除所有空格
import re

s = ' a b c d e f g h i j '
# print(s.strip(''))
# 1
l = []
for i in s:
    if i != ' ':
        l.append(i)
        # print(l)
print("".join(l))
# 2
print(s.replace(' ', ''))
#
# 去除中间空格
rs = re.sub(r'(?<=\S)\s+(?=\S)', '', s)
print(rs)
