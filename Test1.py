squares = [] 
for x in range(5): 
    squares.append(x ** 2) 
print(squares) # Result: [0, 1, 4, 9, 16]

class Person: 
    def __init__(self, name, age): 
        self.name = name 
        self.age = age 
    def greet (self): 
        print("Hello, my name is {self.name}.".format(self=self)) 

p = Person("Alice", 25) 
p.greet() # Output: Hello, my name is Alice.

withpen("test.txt", "r") as file: 
    content=file.read() 
    print(content)