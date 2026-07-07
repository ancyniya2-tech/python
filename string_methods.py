sentence="hello world"
print(sentence.upper())
print(sentence.capitalize())

sentence2="    Ancy Niya   "
print(len(sentence2))

sentence2=sentence2.strip()
print(len(sentence2))
print(sentence2)

sentence3="      python programming    "
print(len(sentence3))
sentence3=sentence3.strip()
print(len(sentence3))
print(sentence3.capitalize())

print(sentence3.index('g'))
print(sentence3.find('g'))

sentence3=sentence3.replace('python',"Java")
print(sentence3)

my_text = "   !!! THiS product iS absolutely AMAZING. amazing quality and amazing service. !!!   "
my_text=my_text.replace('!',"")
my_text=my_text.strip()
my_text=my_text.capitalize()
print(my_text)

my_text=my_text.replace('amazing quality and amazing service',"i like it")
print(my_text)

my_text=my_text.replace('product',"item")
print(my_text)

sentence3="python programming"

st=sentence3.split(',')
print(st)

