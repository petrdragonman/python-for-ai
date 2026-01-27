class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print("bark!")

jerry = Dog("jerry")
print(jerry.name)
jerry.bark()

