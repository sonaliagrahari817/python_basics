# class Factory:
#     a=12 #attribute
#     def hello():  #method
#         print("how r u")
#     print("hello how r u i am getting initialized")
# print(Factory().a)
# Factory().hello()

# object
# class Factory:
#     a=12 #attribute
#     def hello():  #method
#         print("how r u")
# obj=Factory()
# print(obj.a)
# obj.hello()

# constructor
# class Factory:
#     def __init__(self,materials,zips,pockets):
#         self.materials=materials
#         self.zips=zips
#         self.pockets=pockets
#     def show(self):
#         print(f"ur object details are {self.materials},{self.pockets},{self.zips}")

# reebok=Factory("leather",3,2)
# campus=Factory("nylon",3,3)
# print(reebok.pockets)
# print(campus.pockets)
# reebok.show()

# types of attributes-instance and class,types of method-instance, class, static
# class Animal:
#     name="Lion" # class attribute
#     def __init__(self,age):
#         self.age=age #instance attribute
#     def show(self):# instance method
#         print(f"how r u your age is {self.age}")
#     @classmethod
#     def hello(cls):
#         print("how r u brother ")
#     @staticmethod
#     def static():
#         print("how r u")

# obj=Animal(12)
# obj.show()
# obj.hello()
# obj.static()

# inheritence
# class Factorymumbai:  #parent class / superclass
#     a="i am an attribute mentioned inside factory"
#     def hello(self):
#         print("hello i am a method mentioned inside factory")
# class Factorypune(Factorymumbai):  #child class/ subclass
#     pass
# obj=Factorymumbai()
# obj2=Factorypune()
# obj2.hello()

# constructor inheritance
# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def show(self):
#         print(f"hello ur name is {self.name}")
# class Human(Animal):
#     def __init__(self, name,age):
#         super().__init__(name)
#         self.age=age
#     def show(self):
#         print(f"hello ur name is {self.name},{self.age}")
    
# animal1=Animal("lion")
# person1=Human("sonali",21)
# person1.show()
# animal1.show()

# multiple inheritance
# class Animal:
#     name1="lion"
#     def __init__(self,name):
#         pass

# class Human:
#     name2="harsh"
#     def __init__(self,name,age):
#         pass
# class robots(Animal,Human): #jiska name phle hoga ussi parameters inherit honge yaha animal phle to name inherit hoga age ni
#     name3="charli234"
# obj=robots("sonali")
# print(obj.name1)
# print(obj.name2)
# print(obj.name3)

# multilevel inheritance
# class Factory:
#     def __init__(self,materials,zips):
#         self.materials=materials
#         self.zips=zips
# class BhopalFactory(Factory):
#     def __init__(self, materials, zips,color):
#         super().__init__(materials, zips)
#         self.color=color
# class PuneFactory(BhopalFactory):
#     def __init__(self, materials, zips, color,pockets):
#         super().__init__(materials, zips, color)
#         self.pockets=pockets
# obj=PuneFactory()



#polymorphism
# python provides override function
# def show():
#     print("hii how r u")
# def show():
#     print("im the best")
# show()

# method overrriding-here in python overloading not exist
# class Animal:
#     def show(self):
#         print("hello im sonali")
    #   def show(self,name): #that is the part of overloading here overriding performs 
    #   print("im here")
# class Human(Animal):
#     def show(self):
#         print("how r u")
# obj=Human()
# obj.show()

# duck typing-part of polymorphism
# class Animal:
#     def show(self):
#         print("hello this is me")
# class Human:
#     def show(self):
#         print("hello again this is me")
# obj=Animal()
# obj2=Human()
# obj.show()
# obj2.show()


# abstraction
# from abc import ABC,abstractmethod
# class abstract(ABC):
#     @abstractmethod
#     def  perimeter(self):
#         pass
#     @abstractmethod
#     def area(self):
#         pass
# class Square(abstract):
#     def __init__(self,side):
#         self.side=side
#     def perimeter(self):
#         print("i have created")
#     def area(self):
#         print("i have created this")
# class Circle(abstract):
#     def __init__(self,radius):
#         self.radius=radius
#     def perimeter(self):
#         print("i have created")
#     def area(self):
#         print("i have created this")
# obj=Circle(7)
# obj2=Square(12)


# dunder methods
# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def __str__(self):
#         return f"hello how r u and ur name is {self.name}"
#     def __add__(self,other):
#         sum=0
#         for i in other:
#             sum=sum+i.age
#         return f"your sum of ages are {self.age + sum}"
# obj=Animal("lion",12)
# obj2=Animal("dolphin",14)
# obj3=Animal("tiger",30)

# print(obj+(obj2,obj3))

# advance stuff
# decorator
# def decorate(func):
#   def wrapper():
#      print("i will print myself before the function hello")
#      func()
#      print("i will print after the function")
#   return wrapper

# @decorate
# def hello():
#     print("hello i am sonali")
# hello()     

# addition
# def decorate(func):
#   def wrapper(a,b):
#      print("the addition to ur numbers are")
#      func(a,b)
#      print("thanku i hope u liked it")
#   return wrapper
# @decorate
# def addition(a,b):
#     print(f"ur total is {a+b}")
# addition(12,12)  


# addition using kwarngs and args
# def addition(*args): #args are used to capture multiple arguments
#     sum=0
#     for i in args:
#         sum=sum+i
#     print(sum)
# addition(12,12,23,56)

# def addition(**kwargs):  # multiple values dictionery ki trh key values ko capture krna
#     print(kwargs)
# addition(a=12,b=56,c=23)

# def information(**kwargs):
#     print("ur information is\n\n")
#     for i in kwargs:
#         print(f"{i}:{kwargs[i]}")
# information(name="sonali",age=21,designation="ai/ml")


# by the use of kwargs and args we use these in a decorator like in above example
# def decorate(func):
#   def wrapper(*args,**kwargs): #star lgana compulsory hai name jruri ni hai yii ho
#      print("the addition to ur numbers are")
#      func(*args,**kwargs)
#      print("thanku i hope u liked it")
#   return wrapper
# @decorate
# def addition(a,b): #through use of kwargs and args we can pass multiple parameters
#     print(f"ur total is {a+b}")
# addition(12,12)

# list comprehension
# l=[i for i in range(1,21) if i%2==0]
# print(l)

# dictionary comprehension
# l={i:i**2 for i in range(1,10)}
# print(l)

# set comprehnsion
# s={x*x for x in range(10) if x%2==0}
# print(s)

# lambda expression
# addition=lambda a,b:a+b
# print(addition(12,13))

# if-else lambda expression
# s=lambda a:"even" if a%2==0 else "odd"
# print(s(12))

# map function
# using lambda
# a=[1,2,3,4,5]
# result=map(lambda x:x*2,a)
# print(list(result))

# without lambda
# a=[1,2,3,4,5]
# def func(x):
#     return x*2
# result=map(func,a)
# print(list(result))

# filter function-works on true false by filtering out
# def even(x):
#     if x%2==0:
#         return True
#     else:
#         return False
# a=[1,2,3,4,5,6,7,8,9]
# result=filter(even,a)
# print(list(result))

# or using lambda in filter
# a=[1,2,3,4,5,6,7,8,9]
# result=filter(lambda x:True if x%2==0 else False,a)
# print(list(result))


# modules
import my_math
print(my_math.addition(12,12))



    
    




















