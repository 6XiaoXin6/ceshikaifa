from collections import Counter

L = [1, 0, 7, 3, 7, 5, 9, 1, 10]


# 冒泡排序
def bubbleSort(s):
    for i in range(len(L)):
        for j in range(len(L) - i - 1):
            if L[j] > L[j + 1]:
                L[j], L[j + 1] = L[j + 1], L[j]
    return s


# 选择排序（Selection Sort）
def selectionSort(arr):
    for i in range(len(arr) - 1):
        # 记录一下最小数的索引
        min_i = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_i]:
                min_i = j
        # 将找到的最小数放在未排序的索引起始位置
        if i != min_i:
            arr[i], arr[min_i] = arr[min_i], arr[i]

    return arr


# 插入排序（Insertion Sort）
def insertionSort(arr):
    for i in range(1, len(arr)):
        temp = arr[i]
        j = i
        while j > 0 and arr[j - 1] > temp:
            arr[j] = arr[j - 1]
            j -= 1
        arr[j] = temp
    return arr


# # 从小到大排列
# L.sort()
# print(L)
# # 从大到小排序
# L.reverse()
# print(L)
# # 找出列表中出现次数最多/最少的元素
# count_l = Counter(L)
# print(count_l)
# print(count_l.most_common(1))
# print(count_l.most_common(1)[0][0])
# print(count_l.most_common())
# print(count_l.most_common()[-1][0])
# # 找出列表中的最大值/最小值
# # print(max(L))
# # print(min(L))
