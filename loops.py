fruits=['banana','oranges','apple','lemons','mango']

for i in fruits:
    print("hello")



numbers=list(range(100,501,))
odd_numbers=[]
for i in numbers:
    if i%2!=0:
        odd_numbers.append(i)
print(odd_numbers)    

number2=list(range(1, 101))
divisible=[]

for i in number2:
    if i%7==0 and i%5==0:
        divisible.append(i)
print(divisible)

#pin system

lst3=list(range(1, 4))
for i in lst3:
    pin=input('Enter your pin:')
    correct_pin='1234'
    if pin==correct_pin:
        print("Access granted")
        break
    else:
        remaining_attempts=3-i
        if remaining_attempts==0:
            print("Account blocked")
        else:
            print(f"Incorrect pin. You have {remaining_attempts} attempts left.")

