person1={
    'name':'Adam Obama',
    'age':'19',
    'location':'Madaraka',
    'county':'Nairoby city',
    'email':'obamaadam20202@gmail.com',
    'role':'BRS Agent',
}
print(person1)
print(person1['location'])

person1['age']=18
person1['contact']=+254711255818
print(person1)

person1.pop('county')
print(person1)

print(person1.keys())
print(person1.values())
print(person1.items())


person2={
    'name':'brian',
    'age':25,
    'hobbies': ['Chess', 'cycling', 'Photograpy'],
    'Employee_info': {"role": "Developer", "department": "IT"}
}
print(person2['hobbies'][2])
print(person2['Employee_info']['department'])