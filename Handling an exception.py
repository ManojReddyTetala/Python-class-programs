try:
    a = 20
    b = a/0
    print(b)

except ZeroDivisionError:
    print("A number can't be divide by zero")
