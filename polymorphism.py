# Poly --> Many (multiple)
# morph --> Shape

class Animal:
    def __init__(self, name) -> None:
        self.name = name
    
    def make_sound(self):
        print('Animal Making Some Sound')

class Cat(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    
    def make_sound(self):
        print('meow meow')

class Dog(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    
    def make_sound(self):
        print('gheu gheu')

class Goat(Animal):
    def __init__(self, name) -> None:
        super().__init__(name)
    
    def make_sound(self):
        print('beh beh beh')

don = Cat('Real Don')
don.make_sound()

shepard = Dog('Lofi')
shepard.make_sound()

bengol = Goat('Black Bangol')
bengol.make_sound()

less = Goat('gora gori')

animals = [don, shepard, bengol, less]
for animal in animals:
    animal.make_sound()