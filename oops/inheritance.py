class person:
    def __init__(self,name):
        self.name=name
    def display(self):
        print(self.name)
class student(person):
    def study(self):
        print("student is studying",self.name)
s1=student("mohan")
s1.display()
s1.study()

