class Family:
    def __init__(self, address) -> None:
        self.address = address

class School: 
    def __init__(self, id, level) -> None:
        self.id = id
        self.level = level

class Sports:
    def __init__(self, game) -> None:
        self.game = game
    
    def __repr__(self) -> str:
        return 'Nothing'

# Multiple Inheritance 
class Student(Family, School, Sports):
    def __init__(self, address, id, lavel, game) -> None:
        School.__init__(self, id, lavel)
        Sports.__init__(self, game)
        super().__init__(address)

    def __repr__(self) -> str:
        return super().__repr__()

shoyon = Student('Dhaka', 101, 'Entry', 'Football')
print(shoyon)