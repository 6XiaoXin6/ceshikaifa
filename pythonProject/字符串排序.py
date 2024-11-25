# 输入一个非空字符串，去除重复的字符后，从小到大排序输出为一个新字符串
#1
str1 = input()
set1 = set(str1)
list1 = list(set1)
list1.sort(reverse=False)
list1 = "".join(list1)
print(list1)

#2
L=list(set(s))
L.sort()
print("".join(L))

#输入第一行为一个正整数n(1≤n≤1000),下面n行为n个字符串(字符串长度≤100),字符串中只含有大小写字母
row = int(input())
words = []  #创建空列表
for i in range(row):  #使用range进行循环次数
    words.append(input()) #添加输入的字符串
words.sort() #由于python中的sort()函数排序后就是以字典排序的形式进行排序，则使用sort()函数即可
for word in words:
    print(word)

# 输入: message = "the sky is blue"
# 输出: "blue is sky the"
class Solution:
    def reverseMessage(self, message: str) -> str:
        return ' '.join(message.strip().split()[::-1])
