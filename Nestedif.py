age=int(input("Enter your age: "))
age=int(age)
if age>=18:
     license=input("Do you have a valid driving license? (yes/no): ")

     if license.lower() == "yes":
      print("Eligible to drive")
     else:
         print("Not eligible to drive")

else:
        print(" Your too young to drive")

credits=input("Enter your credit score: ")
income=input("Enter your income: ")
credits=float(credits)
income=float(income)

if credits>=700:
    if income>=50000:
         res="Loan approved"
    else:
         res="Credit score is too low"
else:
         res="Income is too low"

account_type=input("Enter account type (Standard/Premium): ")
Standard=input("Enter standard account limit: ")
Premium=input("Enter premium account limit: ")
Standard=int(Standard)
Premium=int(Premium)

if Standard>=500:
     print("Transaction exceeds the limit for standard accounts")
if Standard<500:
     print("Transaction approved")
if Premium>=1000:
     print("Transaction exceeds the limit for premium accounts")
if Premium<1000:
        print("Transaction approved")
else:
        print("Wrong account type")
