'''
object oriented programming basics.
this refers to the a way of organising code using objects and classes. the concept mainly holds 5 major principles.
these include
inheritance. in this principle, we will have child classes and a parent class class. the child class inherits attributes from the parent class.
abstraction. this is basically presenting only the important things and hiding the non important things.
polymorphism. this is having the same method in different classes but calling different behaviours.
Encapusltion. this is bascially keeping data and methods in one class

'''

# inheritance example
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def infor(self):
        return f"{self.name}is {self.age} years and is {self.gender}"


class Woman(Person):
    pass
person1 = Person("musa",22, "male")
print(person1.infor())
woman1 = Woman("jane",59,"female")
print(woman1.infor())


# abstraction class
from abc import ABC, abstractmethod

class Person(ABC):
    @abstractmethod
    def introduce(self):
        pass

class Woman(Person):
    def introduce(self):
        return "Hi, I am Jane."


class Man(Person):
    def introduce(self):
        return "Hi, I am Musa."
    

woman1 = Woman()
print(woman1.introduce())
man1 = Man()
print(man1.introduce())


# polymorphism
class Woman:
    def introduce(self):
        return "Hi, I am Jane."

class Man:
    def introduce(self):
        return "Hi, I am Musa."
    

woman1 = Woman()
man1 = Man()

print(woman1.introduce())
print(man1.introduce())


#Encapusltion
class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age   # private attribute

    def introduce(self):
        return f"Hi, I am {self.name}"

    def get_age(self):
        return self.__age

    def set_age(self, new_age):
        if new_age > 0:
            self.__age = new_age

person1 = Person("Jane", 25)

print(person1.introduce())   # calling a normal method
print(person1.get_age())     # accessing hidden data through a method

person1.set_age(30)          # changing hidden data through a method
print(person1.get_age())