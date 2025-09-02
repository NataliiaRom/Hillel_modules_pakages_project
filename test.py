from sys import path
path.append("D:\\Hillel_modules_pakages_project\\randominfo-master")


from randominfo import Person
person = Person()
print(person.full_name, person.gender, person.country, person.address)

