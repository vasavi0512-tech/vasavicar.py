score = int(input("Enter your score: "))
if score >= 90:
    print("Grade: A")
    print("Remark: Excellent")
elif score >= 75:
    print("Grade: B")
    print("Remark: Very Good")
elif score >= 60:
    print("Grade: C")
    print("Remark: Good")
elif score >= 40:
    print("Grade: D")
    print("Remark: Pass")
else:
    print("Grade: F")
    print("Remark: Fail")
username = input("Enter username: ")
pin = input("Enter PIN: ")
if username == "admin" and pin == "1234":
    print("Login successful")
else:
    print("Invalid username or PIN")