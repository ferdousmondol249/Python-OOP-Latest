class Animal:

    def sound(self):
        print('Animal Sound')

class Dog(Animal):
    def sound(self):
        super().sound()
        print('Bark')


class Cat(Animal):

    def sound(self):
        super().sound()
        print('meow')

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()