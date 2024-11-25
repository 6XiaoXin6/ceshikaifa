# 给定一个数组序列, 需要求选出一个区间, 使得该区间是所有区间中经过如下计算的值最大的一个：
# 区间中的最小数 * 区间所有数的和最后程序输出经过计算后的最大值即可，不需要输出具体的区间
def resoflist(l):
    return l[-1]*sum(l)

N=int(input())
initList=[int(i) for i in (input().split())]
sorted(initList,reverse=True)

# initList.reverse()
print(initList)
[6, 2, 1]
res=[]
for i in range(N):
    # 0:il[0:3:] [6, 2, 1]
    # 1:il[0:2:] [6,2]
    # 2:il[0:1:] [6]
    res.append(resoflist(initList[0:N-i:]))


print(sorted(res)[-1])
# [6 2] 16
# 6 36
# 2 4
#
#
# [6 3 2 1]
# 6 3 2 22
# 6 3 1
# 6 2 1
# 6 3 27
# 6 2
# 6 1
# 6


