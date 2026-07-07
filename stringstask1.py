name="   JOHn.    "
name=name.lower()
name=name.replace('.'," ")
name=name.strip()
print(name)


sentence_one="The Dog Breed is German sherpherd"
print(sentence_one[8:23])

sentence_two="Defeats for the Clinton forces, this was her moment of triumph"
print(sentence_two[16:29])

sentence_three="The lazy dog; ran so fast; it hit the wall." 
sentence_four=sentence_three.split(';')
print(sentence_three)
print(len(sentence_four))


first_name="  Joh.n"
last_name="   Do,e"
first_name=first_name.replace('.','')
first_name=first_name.strip()
print(first_name)
last_name=last_name.replace(',','')
last_name=last_name.strip()
print(last_name)
Full_name=first_name+" "+last_name
print(Full_name)

stringr='["E","W","C"]'
stringr=stringr.replace('"','')
stringr=stringr.replace(',','')
stringr=stringr.replace('[','')
stringr=stringr.replace(']','')
print(stringr)