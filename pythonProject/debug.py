# def find_average(value):
#     check_input(value)
#     result = 0
#     for s in value:
#         result += validate_number(extract_number(remove_quotes(s)))
#     return result / len(value)
#
#
# def prepare_values():
#     return ["'apple 1'", "orange 2", "'tomato 3'"]
#
#
# def extract_number(s):
#     return int(s.split()[1])
#
#
# def check_input(value):
#     if (value is None) or (len(value) == 0):
#         raise ValueError(value)
#
#
# def remove_quotes(s):
#     if len(s) > 1 and s[0] == "'" and s[-1] == "'":
#         return s[1:-1]
#     return s
#
#
# def validate_number(number):
#     if number < 0:
#         raise ValueError(number)
#     return number
#
#
# average = find_average(prepare_values())
# print("The average is ", average)
# L = [1, 2, 3]
# print(L)
# print(str(L))
# from functools import reduce
# s='ABS'
# n=reduce(lambda x,y:x*26+y,[ord(i)-64 for i in s])
# print(n)
s='qweasd'
s1=s[::-1]
print(s1)
print(s)