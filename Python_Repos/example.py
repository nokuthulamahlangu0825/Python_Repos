# Practise file


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print("Hello, my name is {self.name}.".format(self=self))


p = Person("Alice", 28)
p.greet()  # Output: Hello, my name is Alice.
