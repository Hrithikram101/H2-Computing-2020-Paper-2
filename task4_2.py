class Person:
    def __init__(self,full_name,date_of_birth):
        self.full_name = full_name
        self.date_of_birth = date_of_birth

    def is_adult(self):
        age = 2026 - int(self.date_of_birth[:4])
        if age > 18:
            return True
        else:
            return False

    def screen_name(self):
        comb = ''
        final = ''
        for name in self.full_name.split(' '):
            comb += name
        final = comb + self.date_of_birth[5:7]+self.date_of_birth[8:]
        return final
class Staff(Person):
    def __init__(self,full_name,date_of_birth):
        super().__init__(full_name,date_of_birth)
    def screen_name(self):
        return f"Staff: {super().screen_name()}"
    def is_adult(self):
        return True
class Student(Person):
    def __init__(self,full_name,date_of_birth):
        super().__init__(full_name,date_of_birth)
    def is_adult(self):
        return False    
with open("people.txt",'r') as file:
    lst = []
    count = 0
    class_map = {
    "Staff": Staff,
    "Student": Student,
    "Person": Person}
    for line in file:
        lst.append(line.strip().split(','))
        count += 1
    for rep in range(count):
        role = class_map[lst[rep][-1]]
        instance = role(lst[rep][0],lst[rep][1])


