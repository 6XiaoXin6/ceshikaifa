#倒序
# 1
s='abc'
print(s[::-1])
# 2
L=list(s)
L.reverse()
print(L)
print("".join(L))
# print(s.reverse())
# 3
l=len(s)
a=[]
while l>0:
    a.append(s[l-1])
    l-=1
print(''.join(a))