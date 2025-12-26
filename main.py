def myfunction1(n):
    if n <= 0:
        return
    for i in range(n):
        print("911")
    myfunction1(n // 2)
    myfunction1(n // 3)

def myfunction2(n):
    if n <= 1:
        return
    print("911")
    myfunction2(n - 1)