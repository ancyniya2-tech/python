my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency": "KES"}], 987, (76,"John")]
print(my_ds[3][2]["currency"])
print(my_ds[2])
print(my_ds[3][1])
my_ds[3][2]["amount"]=90
print(my_ds)

my_ds[4] = int(str(my_ds[4])[::-1])
print(my_ds[4])

my_ds[5]=(76,"jane")
print(my_ds)