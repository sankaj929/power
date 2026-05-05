def computerpower(x,y):
    result = 1

    while (y > 0):
        if (y % 2 == 1):
            X= X * X
            Y>>=1

        else:
            result = result * x
            y = y -1

    return result
x=int(input("Enter the base number : "))
y=int(input("Enter the power : "))
print(x, "raised to the power", y, "is", computerpower(x,y))