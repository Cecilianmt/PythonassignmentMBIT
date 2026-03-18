# Dog class
class Dog:
    def make_sound(self):
        print("Dog barks")


# Cat class
class Cat:
    def make_sound(self):
        print("Cat meows")


# Function that works with any object having make_sound()
def process_sound(sound_object):
    sound_object.make_sound()


# Create objects
dog = Dog()
cat = Cat()

# Function works for both objects
process_sound(dog)
process_sound(cat)