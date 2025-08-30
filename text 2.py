# Parent Class (Base Class)
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound."

# Child Class (Derived Class)
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # Call the parent class constructor
        self.breed = breed
    
    def speak(self):  # Method overriding
        return f"{self.name} barks."

# Creating instances
animal = Animal("Generic Animal")
dog = Dog("Rex", "Golden Retriever")

print(animal.speak())  # Output: Generic Animal makes a sound.
print(dog.speak())  # Output: Rex barks.
