password = input("Enter password: ")

length = len(password)>=8
upper = any(char.isupper() for char in password)
lower = any(char.islower() for char in password)
digit = any(char.isdigit() for char in password)
special = any(char in "!@#$%&*" for char in password)

score = sum([length, upper, lower, digit, special])
if score <=2:
    print("it is soo weak password kumar")
elif score ==3 or score == 4:
    print("it is medium password kumar")
else:
    print("wow it is strong password kumar")        