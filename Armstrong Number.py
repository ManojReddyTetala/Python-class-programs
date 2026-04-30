n = int(input("Enter a number : "))
temp = n
sum = 0
digits = len(str(n))
while temp > 0:
  digit  = temp % 10
  sum = sum + digit**digits
  temp = temp // 10

if sum == n :
  print(f"{n} is a Armstrong number")
else : print(f"{n} is not a Armstrong number")
