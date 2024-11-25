def f(path1,key,path2):
    with open(path1,"r") as file:
        for	x in file.read():
            if "上海" in x:
                with open(path2,"a") as file:
                    file.write(x)

