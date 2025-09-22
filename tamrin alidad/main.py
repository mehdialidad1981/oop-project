from house import Home
home = Home("100","tehran","2","2023")
print(home.__dict__)

from dars import Lesson
lesson = Lesson("history","2","rad")
print(lesson.__dict__)

from person import Person
person = Person("ali","rade","0077682593","1998-03-23","tehran")
print(person.__dict__)

from product import Product
product = Product("chocolate","baraka","1500","2026-05-01")
print(product.__dict__)

from sim_card import SimCard
simcard = SimCard("09128882323","hamrah aval","hamrah aval")
print(simcard.__dict__)

from turn import Turn
turn = Turn("59","same","2024-06-01","12:30","700")
print(turn.__dict__)
