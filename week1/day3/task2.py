student={"name":"Akshaya","age":21,"course":"Python"}
print(student.keys()) # dict_keys(['name', 'age', 'course'])
print(student.values()) # dict_values(['Akshaya', 21, 'Python'])
print(student.items()) # dict_items([('name', 'Akshaya'), ('age', 21), ('course', 'Python')])
print(student.get("name")) # Akshaya
student.update({"age":22})
print(student) # {'name': 'Akshaya', 'age': 22, 'course': 'Python'}
student.pop("course")
print(student) # {'name': 'Akshaya', 'age': 22}
student.clear()
print(student) # {}
