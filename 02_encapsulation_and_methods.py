# ============================================================
# ENCAPSULATION AND ABSTRACTION
# ============================================================




# ============================================================
# PUBLIC vs. NON-PUBLİC ATTRIBUTES
# ============================================================
# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#
# my_car = Car("Porche","911 Carrera",2020)
# print(my_car.brand)
# print(my_car.model)
# print(my_car.year)
#
# my_car.year = 56000
# print(my_car.year)

# ------------------------------------------------------------
# class Student:
#     def __init__(self,student_id, name, age,gpa):
#         self.student_id = student_id
#         self.name = name
#         self.age = age
#         self.gpa = gpa
#
# student_mete = Student("240709007","Metehan Çelebi",20,2.47)
# print(student_mete.student_id)
# print(student_mete.name)
# print(student_mete.age)
# print(student_mete.gpa)

# ------------------------------------------------------------
# class Backpack:
#     def __init__(self):
#         self.items = []
#
# my_backpack = Backpack()
# print(my_backpack.items)

# ------------------------------------------------------------
# class Movie:
#
#     id_counter = 1
#     def __init__(self, title, year,language,rating):
#         self.id = Movie.id_counter
#         self.title = title
#         self.year = year
#         self.language = language
#         self.rating = rating
#
#         Movie.id_counter += 1
#
# my_movie = Movie("Spiderman 2",2006,"English",4.3)
# your_movie = Movie("Batman",2008,"English",4.7)
#
# print(my_movie.id)
# print(your_movie.id)




# ============================================================
# NAME MANGLİNG
# ============================================================
# class Backpack:
#     def __init__(self):
#         self.items = []
#
# my_backpack = Backpack()
# print(my_backpack._Backpack__items)




# ============================================================
# PROPERTIES,GETTERS,and SETTERS
# ============================================================




# ============================================================
# INTRODUCTION TO GETTERS
# ============================================================
# class Movie:
#     def __init__(self, title,rating):
#         self._title = title
#         self.rating = rating
#
#     def get_title(self):
#         return self._title
#
# my_movie = Movie("The Godfather",4.8)
# print(my_movie.get_title())




# ============================================================
# INTRODUCTION TO SETTERS
# ============================================================
# class Dog:
#     def __init__(self, name, age):
#         self._name = name
#         self.age = age
#
#     def get_name(self):
#         return self._name
#
#     def set_name(self, new_name):
#         if isinstance(new_name, str) and new_name.isalpha():
#             self._name = new_name
#         else:
#             print("Please enter a valid name.")
#
#
# my_dog = Dog("Nora", 14)
#
# print("My dog is:", my_dog.get_name())
#
# my_dog.set_name("Norita")
#
# print("Her new name is:", my_dog.get_name())




# ============================================================
# GETTERS AND SETTERS
# ============================================================
# class Backpack:
#     def __init__(self):
#         self._items = []
#
#     def get_items(self):
#         return self._items
#
#     def set_items(self, new_items):
#         if isinstance(new_items, list):
#             self._items = new_items
#         else:
#             print("Please enter a valid list of items")
#
# my_backpack = Backpack()
# print(my_backpack.get_items())
#
# my_backpack.set_items(["apple", "banana", "orange"])
# print(my_backpack.get_items())

# ============================================================
# class Circle:
#     def __init__(self, radius):
#         self._radius = radius
#
#     def get_radius(self):
#         return self._radius
#
#     def set_radius(self, new_radius):
#         if isinstance(new_radius, float) and new_radius > 0:
#             self._radius = new_radius
#         else:
#             print("Please Enter a valid value for the radius")
#
# my_circle = Circle(5.0)
# print(my_circle.get_radius())
#
# my_circle.set_radius(10.5)
# print(my_circle.get_radius())




# ============================================================
# THE PYTHONIC WAY
# ============================================================
# class Dog:
#     def __init__(self,age):
#         self.age = age
#
#     def get_age(self):
#         return self._age
#
#     def set_age(self,new_age):
#         if isinstance(new_age,int) and 0 < new_age < 30:
#             self._age = new_age
#         else:
#             print("Please enter a valid age")
#
#     age = property(get_age,set_age)
#
#
# my_dog = Dog(8)
# print(f"My Dog is {my_dog.age} years old")
# print("One year later...")
#
# my_dog.age += 1
# print(f"My dog is now {my_dog.age} years old")




# ============================================================
# PROPERTIES
# ============================================================
# class Circle:
#
#     VALID_COLORS = ("RED","BLUE","GREEN")
#
#     def __init__(self,radius,color):
#         self.radius = radius
#         self.color = color
#
#     def get_radius(self):
#         return self._radius
#
#     def set_radius(self,new_radius):
#         if isinstance(new_radius,int) and new_radius > 0:
#             self._radius = new_radius
#         else:
#             print("Please Enter a Valid Radius")
#
#     radius = property(get_radius,set_radius)
#
#     def get_color(self):
#         return self._color
#
#     def set_color(self,new_color):
#         if new_color in Circle.VALID_COLORS:
#             self._color = new_color
#         else:
#             print("Please Enter a valid color")
#
#     color = property(get_color,set_color)
#
# my_circle = Circle(10,"BLUE")
# print(my_circle.radius)
# my_circle.radius = 20
# print(my_circle.radius)
#
# print(my_circle.color)
# my_circle.color = "RED"
# print(my_circle.color)




# ============================================================
# THE @PROPERTY DECORATOR
# ============================================================
# class Movie:
#     def __init__(self,title,rating):
#         self.title = title
#         self.rating = rating
#
#     @property
#     def rating(self):
#         print("Calling the getter...")
#         return self._rating
#
#     @rating.setter
#     def rating(self,new_rating):
#         if 1.0 <= new_rating <= 5.0:
#             self._rating = new_rating
#         else:
#             print("The rating is out of range")
#
# favorite_movie = Movie("TITANIC",4.3)
# print(favorite_movie.rating)

# ============================================================
# class Backpack:
#     def __init__(self):
#         self.items = []
#
#     @property
#     def items(self):
#         return self._items
#
#     @items.setter
#     def items(self, new_items):
#         if isinstance(new_items, list):
#             self._items = new_items
#         else:
#             print("Please enter a valid list of items")
#
# my_backpack = Backpack()
#
# print(my_backpack.items)
# my_backpack.items = ["Water Bottle","Sleeping Bag"]
# print(my_backpack.items)




# ============================================================
# INTRODUCTION TO METHODS
# ============================================================
# class Circle:
#
#     def __init__(self, radius):
#         self.radius = radius
#
#     def find_diameter(self):
#         print(f"Diameter: {self.radius*2}")

# ============================================================
# class Backpack:
#     def __init__(self):
#         self.items = []
#
#     @property
#     def items(self):
#         return self._items
#
#     def add_item(self, item):
#         if isinstance(item, str):
#             self.items.append(item)
#         else:
#             print("Please provide a valid item")
#
#     def remove_item(self, item):
#         if item in self._items:
#             self._items.remove(item)
#             return 1
#         else:
#             return 0
#
#     def has_item(self,item):
#         return item in self.items




# ============================================================
# CALLING A METHOD
# ============================================================
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     def find_diameter(self):
#         return 2 * self.radius
#
# my_circle = Circle(5)
# print(my_circle.find_diameter())

# ============================================================
# class Backpack:
#     def __init__(self):
#         self._items = []
#
#     @property
#     def items(self):
#         return self._items
#
#     def add_item(self,item):
#         if isinstance(item,str):
#             self._items.append(item)
#         else:
#             print("Please provide a valid item")
#
#     def remove_item(self,item):
#         if item in self._items:
#             self._items.remove(item)
#             return 1
#         else:
#             print("This item is not in the backpack")
#             return 0
#
#     def has_item(self,item):
#         return item in self._items
#
# my_backpack = Backpack()
# print(my_backpack.items)
#
# my_backpack.add_item(["apple","banana","Water Bottle"])
# print(my_backpack.items)
#
# my_backpack.add_item("pencil")
# print(my_backpack.items)




# ============================================================
# DEFAULT ARGUMENTS
# ============================================================
# class Player:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def move_up(self,change=5):
#         self.y += change
#
#     def move_down(self,change=5):
#         self.y -= change
#
#     def move_left(self,change=2):
#         self.x -= change
#
#     def move_right(self,change=2):
#         self.x += change
#
# my_player = Player(5,10)
# print(my_player.y)
#
# my_player.move_up(8)
# print(my_player.y)
#
# my_player.move_down(8)
# print(my_player.y)