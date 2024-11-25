# 列表生成式可以看成是匿名函数,也遵守函数三要素

L2 = [i.lower() for i in L1 if isinstance(i,str)]
[m + n for m in 'ABC' for n in 'XYZ']