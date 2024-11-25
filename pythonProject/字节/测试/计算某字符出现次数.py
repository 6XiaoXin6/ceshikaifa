from collections import Counter

a = input()
b = input()


# 1
def f(s, c):
    s1 = s.lower()
    s2 = Counter(s1)
    for i in s2.keys():
        if i == c.lower():
            return s2[i]
    return 0


print(f(a, b))
# 2
s = input().lower()
c = input().lower()
print(a.count(c))
