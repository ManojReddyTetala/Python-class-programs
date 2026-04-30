email = input("Enter mail id : ")

if '@' in email and '.' in email:
    if email.index('@') < email.rindex('.'):
        print("Valid mail")
    else:
        print("Invalid mail")
else:
    print("Invalid mail")
