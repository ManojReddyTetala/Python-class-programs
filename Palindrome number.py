n = int(input("Enter a number : "))
temp = n
rev = 0
digits = len(str(n))
while temp > 0:
  digit  = temp % 10
  rev = rev*10 + digit
  temp = temp // 10

if rev == n :
  print(f"{n} is a Palindrome number")
else : print(f"{n} is not a Palindrome number")
