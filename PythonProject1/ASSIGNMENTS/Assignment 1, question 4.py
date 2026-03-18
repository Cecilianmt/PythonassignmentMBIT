class Animal:
    def make_sound(self):
        print("make sound")

class Dog(Animal):
    def make_sound(self):
        print("barks")

class Cat(Animal):
    def make_sound(self):
        print("meows")

def process_sound(animal:Animal):
    print(animal.make_sound())

#Creating object for Dog class
dusty=Dog()

#creating object for Cat class
lacy=Cat()

process_sound(lacy)
