#инкапсуляция
class Person:
    def __init__(self, age):
        self.__age = age
    
    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if new_age <= 0 or new_age > 110:
            raise ValueError ('Age is nonreslistic')
        self.__age =  new_age
        
# p = Person(19)
# p.set_age(25)
# print(p.get_age())
# p.set_age(-5)

#наследование 
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return "I am an animal"
    
class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"
    
dog = Dog("Buddy")
cat = Cat("Kitty")
print(cat.name, cat.speak())
print(dog.name, dog.speak())


#полиморфизм
class Vehicle:
    def move(self):
        return "vehicle is moving"
    
class Car(Vehicle):
    def move(self):
        return "car is driving"

class Bicycle(Vehicle):
    def move(self):
        return "Bicycle is pedaling"

def move(vehicle):
        return vehicle.move()

car = Car()
bike = Bicycle()
print(move(car))
print(move(bike))

#абстракция
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, height, width):
        self.height = height
        self.width = width
    def area(self):
        return self.height * self.width
      
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius**2
    
circle = Circle(7)
rectangle = Rectangle(10, 5)

print(rectangle.area())
print(circle.area())