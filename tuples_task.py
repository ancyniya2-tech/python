number=(10, 20,30,40,50)
x=list(number)
x.append(60)
number=tuple(x)
print(number)

values=(15,5,30,25,10)
ascending= sorted(values)
print(ascending)

fruits=("apple","banana","cherry","banana","mango","banana")
count=fruits.count("banana")
print(count)
new_fruits= tuple(fruit for fruit in fruits if fruit!="banana")
print(new_fruits)


name=("Alice","Bob","Charlie","David")
name_list=list(name)
name_list.sort(reverse=True)
print(name_list)

colors=("red","blue","green")
colors2=list(colors)
colors2.insert(1, "yellow")
colors2.append("purple")
colors2.append("orange")
print(colors2)