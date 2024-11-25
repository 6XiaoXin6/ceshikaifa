# 1判断一个字符串是不是回文字符串
s = input('请输入一个字符串：')
if not s:
    print('请不要输入空字符串！')
    s = input('请重新输入一个字符串：')

a = reversed(list(s))
if list(a) == list(s):
    print('您所输入的字符串是回文')
else:
    print('您所输入的字符串不是回文')

# 2判断一个数是不是回文数
x=input("请输入一个整数：")
if x==x[::-1]:
    print("是回文数。")
else:
    print("不是回文数。")


x=input("请输入一个整数：")
print("是回文数。") if x==x[::-1] else print("不是回文数。")