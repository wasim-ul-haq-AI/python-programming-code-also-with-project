# 1. Simple class and object
class Student:
    name = "Ali"

obj = Student()
print(obj.name)



# 2. Class with method
class Person:
    def greet(self):
        print("Hello")

p = Person()
p.greet()



# 3. Constructor (__init__)
class Car:
    def __init__(self, brand):
        self.brand = brand

c = Car("Toyota")
print(c.brand)



# 4. Instance variables
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

e = Employee("Ahmed", 50000)
print(e.name, e.salary)



# 5. Multiple objects
class Mobile:
    def __init__(self, model):
        self.model = model

m1 = Mobile("Samsung")
m2 = Mobile("iPhone")
print(m1.model, m2.model)



# 6. Class variable
class College:
    college_name = "ABC College"
    def __init__(self, name):
        self.name = name

s1 = College("Ali")
s2 = College("Sara")
print(s1.name, s1.college_name)
print(s2.name, s2.college_name)



# 7. Instance method
class Calculator:
    def add(self, a, b):
        return a + b

cal = Calculator()
print(cal.add(3, 4))



# 8. Encapsulation (private variable)
class Bank:
    def __init__(self, balance):
        self.__balance = balance

    def show_balance(self):
        print(self.__balance)

b = Bank(1000)
b.show_balance()



# 9. Getter and Setter
class User:
    def __init__(self):
        self.__age = 0

    def set_age(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

u = User()
u.set_age(20)
print(u.get_age())



# 10. Single inheritance
class Animal:
    def speak(self):
        print("Animal sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

d = Dog()
d.speak()
d.bark()



# 11. Method overriding
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")

c = Child()
c.show()



# 12. Multilevel inheritance
class A:
    def showA(self):
        print("Class A")

class B(A):
    def showB(self):
        print("Class B")

class C(B):
    def showC(self):
        print("Class C")

obj = C()
obj.showA()
obj.showB()
obj.showC()



# 13. Multiple inheritance
class Father:
    def skill1(self):
        print("Driving")

class Mother:
    def skill2(self):
        print("Cooking")

class Child(Father, Mother):
    pass

c = Child()
c.skill1()
c.skill2()



# 14. Polymorphism (same method name)
class Bird:
    def sound(self):
        print("Bird sound")

class Crow(Bird):
    def sound(self):
        print("Caw Caw")

class Sparrow(Bird):
    def sound(self):
        print("Chirp Chirp")

for b in (Crow(), Sparrow()):
    b.sound()



# 15. Operator overloading
class Number:
    def __init__(self, x):
        self.x = x

    def __add__(self, other):
        return self.x + other.x

n1 = Number(5)
n2 = Number(7)
print(n1 + n2)



# 16. Method overloading (using default args)
class Math:
    def add(self, a, b=0, c=0):
        return a + b + c

m = Math()
print(m.add(2))
print(m.add(2, 3))
print(m.add(2, 3, 4))



# 17. Abstract class
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def area(self):
        return 4 * 4

s = Square()
print(s.area())



# 18. Static method
class Utils:
    @staticmethod
    def info():
        print("Utility method")

Utils.info()



# 19. Class method
class Company:
    name = "Tech Ltd"

    @classmethod
    def show_name(cls):
        print(cls.name)

Company.show_name()



# 20. Real-world example
class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show(self):
        print(self.name, self.balance)

acc = Account("Ali", 1000)
acc.deposit(500)
acc.show()
