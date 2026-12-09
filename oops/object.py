class car:
    def __init__(self,brand,color):    
        self.brand=brand
        self.color=color
    def display(self):
        print("brand of the car: ",self.brand)
        print("color of the class: ",self.color)
s1=car("tayato","red")
s2=car("bmw","black")
s1.display()
s2.display()

