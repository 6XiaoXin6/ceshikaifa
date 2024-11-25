# 找出列表中出现次数最多/最少的元素
from collections import Counter

L = [1, 0, 7, 3, 7, 5, 9, 1, 10]

count_l = Counter(L)
print(count_l)
print(count_l.most_common(1))
print(count_l.most_common(1)[0][0])
print(count_l.most_common())
print(count_l.most_common()[-1][0])
