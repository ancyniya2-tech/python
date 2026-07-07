number=list(range(1,51))
print(number)

divisible=[]

for num in number:
    if num%7==0 or num%5==0:
        divisible.append(num)


print(divisible)


number2=list(range(10,41))
total=sum(number2)
number2=len(number2)
print(number2)
print(total)
average=total/number2
print(average)

number3=list(range(10,51))
print(number3)

odd_numbers=[]

for num in range(11, 51,2):
    odd_numbers.append(num)

print(odd_numbers[:10])

#numbers=input("Enter a number: ")
#numbers=int(numbers)

#for i in range(1,11):
 #   print(numbers, "x", i,"=", numbers*i)



count=0
for num in range(1, 51):
    if num%2==0:
        count+=1
print("Total even numbers =", count)
