# ============================================================
# CLASSES IN PYTHON: INITIAL SYNTAX
# ============================================================
# class Backpack:
#     pass

# ------------------------------------------------------------
# class ClassName:
#     Class Attributes
#     _init_()
#     Methods




# ============================================================
# INSTANCE ATTRIBUTES: __init__()
# ============================================================
# class House:
#
#     def __init__(self, price):
#         self.price = price

# ------------------------------------------------------------
# class Backpack:
#     def __init__(self,items):
#         self.items = []



# ============================================================
# INTRODUCTION TO SELF
# ============================================================
# class Backpack:
#     def __init__(self,color,size):
#         self.items = []
#         self.color = color
#         self.size = size




# ============================================================
# DEFINE INSTANCE ATTRIBUTES
# ============================================================
# class Circle:
#     def __init__(self,radius):
#         self.radius = radius
#         self.color = "Red"

# ------------------------------------------------------------
# class Rectangle:
#     def __init__(self,length,width):
#         self.width = width
#         self.length = length
#         self.color = "Blue"

# ------------------------------------------------------------
# class Movie:
#     def __init__(self,title,year,language,rating):
#         self.title = title
#         self.year = year
#         self.language = language
#         self.rating = rating




# ============================================================
# CREATING INSTANCES
# ============================================================
# class Backpack:
#     def __init__(self):
#         self.items = []
#
# my_backpack = Backpack()
# print(my_backpack)

# ------------------------------------------------------------
# class Circle:
#     def __init__(self,radius):
#         self.radius = radius
#
# my_circle = Circle(5)
# print(my_circle.radius)

# ------------------------------------------------------------
# class Rectangle:
#     def __init__(self,width,lenght):
#         self.width = width
#         self.lenght = lenght
#
# my_rectangle = Rectangle(3,6)
# print(my_rectangle)

# ------------------------------------------------------------
# class Dog:
#
#     def __init__(self, age, name, is_male, weight):
#         self.age = age
#         self.name = name
#         self.is_male = is_male
#         self.weight = weight
#
# my_dog = Dog(5, "Yogi", True, 15)
#
# print(my_dog)




# ============================================================
# ACCESSING INSTANCE ATTRIBUTES
# ============================================================
# class Backpack:
#     def __init__(self):
#         self.items = ["Water Bottle","Pencils"]
#
# my_backpack = Backpack()
# print(my_backpack.items)




# ============================================================
# ACCESS INSTANCE ATTRIBUTES
# ============================================================
# class Movie:
#     def __init__(self, title,year,language,rating):
#         self.title = title
#         self.year = year
#         self.language = language
#         self.rating = rating
#
# my_favorite_movie = Movie("Pride and prejudice",2005,"English",4.8)
# your_favorite_movie = Movie("Avengers",2019,"English",4.3)

# print("My favorite movie: ")

# print(my_favorite_movie.title)
# print(my_favorite_movie.year)
# print(my_favorite_movie.language)
# print(my_favorite_movie.rating)

# print(" ")

# print("Your favorite movie: ")

# print(your_favorite_movie.title)
# print(your_favorite_movie.year)
# print(your_favorite_movie.language)
# print(your_favorite_movie.rating)




# ============================================================
# DEFAULT ARGUMENTS
# ============================================================
# class Circle:
#     def __init__(self,radius=5):
#         self.radius = radius
#
# my_circle = Circle()
# print(my_circle.radius)




# ============================================================
# UPDATING INSTANCE ATTRIBUTES
# ============================================================
# class Backpack:
#     def __init__(self,color):
#         self.items = []
#         self.color = color
#
# my_backpack = Backpack("Red")
# your_backpack = Backpack("Yellow")
# print(my_backpack.color)
# your_backpack.color = "Green"
# print(your_backpack.color)




# ============================================================
# MODIFY/UPDATE INSTANCE ATTRIBUTES
# ============================================================
# class Circle:
#     def __init__(self,radius,color):
#         self.radius = radius
#         self.color = color
#
# my_circle = Circle(5,"red")
# print(my_circle.radius)
# print(my_circle.color)
#
# my_circle.radius = 15
# my_circle.color = "blue"
#
# print(my_circle.radius)
# print(my_circle.color)




# ============================================================
# BACTERIUM CLASS AND INSTANCE CREATION
# ============================================================
# class Bacterium:
#
#     def __init__(self, name, shape, classification, life_counter, speed, x, y):
#         self.name = name
#         self.shape = shape
#         self.classification = classification
#         self.life_counter = life_counter
#         self.speed = speed
#         self.x = x
#         self.y = y
#
#
# bacterium1 = Bacterium("E. coli", "Rod", "Gram-negative", 100, 5, 10, 20)
# bacterium2 = Bacterium("Staphylococcus aureus", "Spherical", "Gram-positive", 80, 3, 30, 50)
# bacterium3 = Bacterium("Vibrio cholerae", "Curved rod", "Gram-negative", 120, 7, 60, 90)




# ============================================================
# BAKERY-MANAGEMENT SYSTEM - OOP DEBUGGING
# ============================================================
# class Donut:
#
#     def __init__(self, flavor, toppings, filling, size):
#         self.flavor = flavor
#         self.toppings = toppings
#         self.filling = filling
#         self.size = size
#
# ------------------------------------------------------------
# class Customer:
#
#     def __init__(self, name, age, address, favorite_dessert):
#         self.name = name
#         self.age = age
#         self.address = address
#         self.favorite_dessert = favorite_dessert
#
# ------------------------------------------------------------
# class Cake:
#
#     def __init__(self, flavor, price, quality):
#         self.flavor = flavor
#         self.price = price
#         self.quality = quality
#
#
# donut = Donut("Chocolate", "Sprinkles", "Vanilla", "Large")
# customer = Customer("John", 25, "London", "Donut")
# cake = Cake("Strawberry", 20, "Premium")
#
# print(donut.flavor)
# print(customer.name)
# print(cake.price)




# ============================================================
# DEFINE CLASS ATTRIBUTES
# ============================================================
# class Dog:
#
#     species = "Canis Lupus"
#
#     def __init__(self, name, age,breed):
#
#         self.name = name
#         self.age = age
#         self.breed = breed

# ------------------------------------------------------------
# class Backpack:
#
#     max_num_items = 10
#
#     def __init__(self):
#         self.items = []




# ============================================================
# USER CLASS WITH CLASS AND INSTANCE ATTRIBUTES
# ============================================================
# class User:
#
#     default_language = "English"
#
#     def __init__(self, name, username, language="English"):
#         self.name = name
#         self.username = username
#         self.language = language
#
#
# user1 = User("John", "john123")
# user2 = User("Alex", "alex456", "French")
#
# print(User.default_language)
# print(user1.language)
# print(user2.language)




# ============================================================
# ACCESSING CLASS ATTRIBUTES
# ============================================================
# class Movie:
#     id_counter = 1
#
#     def __init__(self,title,rating):
#         self.id = Movie.id_counter
#         self.title = title
#         self.rating = rating
#
#         Movie.id_counter += 1
#
# my_movie = Movie("Sense and Sensibility",4.5)
# your_movie = Movie("Legends of the Fall",4.7)
#
# print(my_movie.id)
# print(your_movie.id)

# ------------------------------------------------------------
# class Backpack:
#
#     max_num_items = 10
#     def __init__(self):
#         self.items = []
#
# my_backpack = Backpack()
# your_backpack = Backpack()
#
# print(Backpack.max_num_items)
# print(my_backpack.max_num_items)
# print(your_backpack.max_num_items)




# ============================================================
# MODIFYING CLASS ATTRIBUTES
# ============================================================
# class Circle:
#
#     radius = 5
#     def __init__(self, color):
#         self.color = color
#
# print(Circle.radius)
#
# my_circle = Circle("Blue")
# your_circle = Circle("Green")
#
# print(my_circle.radius)
# print(your_circle.radius)
#
# Circle.radius = 10
# print(Circle.radius)
# print(my_circle.radius)
# print(your_circle.radius)

# ------------------------------------------------------------
# class Pizza:
#
#     price = 12.99
#
#     def __init__(self, description, toppings,crust):
#         self.description = description
#         self.toppings = toppings
#         self.crust = crust
#
# print(Pizza.price)
#
# my_pizza = Pizza("Margharita",["Basil","Mushrooms"],"New York Style")
# print(my_pizza.price)
#
# Pizza.price = 13.99
# print(Pizza.price)
# print(my_pizza.price)

# ------------------------------------------------------------
# class Backpack:
#     max_num_items = 10
#
#     def __init__(self):
#         self.items = []
#
# print(Backpack.max_num_items)
#
# my_backpack = Backpack()
# print(my_backpack.max_num_items)
#
# Backpack.max_num_items = 15
# print(Backpack.max_num_items)
# print(my_backpack.max_num_items)