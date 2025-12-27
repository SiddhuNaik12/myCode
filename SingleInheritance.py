class Parent:
    def show(self):
        print("parent class")
class Child(Parent):
    def display(self):
        print("child class")
c=Child()
c.show()
c.display()