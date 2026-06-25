class Book:
    def __init__(self, name) -> None:
        self.name = name
    def read(self):
        # pass
        raise NotImplementedError

class Physics(Book):
    def __init__(self, name, lab):
        self.lab = lab
        super().__init__(name)
    
    def read(self):
        print('reading physis vector chapter')

topon = Physics('Topon', True)
# print(issubclass(topon, Book))
print(issubclass(Physics, Book))
print(isinstance(topon, Physics))
print(isinstance(topon, Book))

topon.read()