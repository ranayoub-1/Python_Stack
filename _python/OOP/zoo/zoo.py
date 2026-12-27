class Animal:
    def __init__(self, name, age, health=100, happiness=100):
        self.name = name
        self.age = age
        self.health = health
        self.happiness = happiness

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Health: {self.health}")
        print(f"Happiness: {self.happiness}")

    def feed(self):
        self.health += 10
        self.happiness += 10
        return self


class Lion(Animal):
    def __init__(self, name, age):
        super().__init__(name, age, 80, 70)
        self.mane_color = "Golden"

    def display_info(self):
        super().display_info()
        print(f"Mane Color: {self.mane_color}")

    def feed(self):
        super().feed()
        self.happiness += 5
        return self


class Tiger(Animal):
    def __init__(self, name, age):
        super().__init__(name, age, 85, 75)
        self.stripe_color = "Black"

    def display_info(self):
        super().display_info()
        print(f"Stripe Color: {self.stripe_color}")

    def feed(self):
        super().feed()
        self.health += 5
        return self


class Monkey(Animal):
    def __init__(self, name, age):
        super().__init__(name, age, 70, 80)
        self.favorite_food = "Banana"

    def display_info(self):
        super().display_info()
        print(f"Favorite Food: {self.favorite_food}")

    def feed(self):
        super().feed()
        self.happiness += 10
        return self


class Zoo:
    def __init__(self, zoo_name):
        self.name = zoo_name
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)
        return self

    def print_all_info(self):
        print("-" * 30, self.name, "-" * 30)

        for animal in self.animals:
            animal.display_info()
            print("-" * 30)

    def feed_all_animals(self):
        for animal in self.animals:
            animal.feed()
        return self


zoo1 = Zoo("John's Zoo")

zoo1.add_animal(Lion("Nala", 4))
zoo1.add_animal(Lion("Simba", 5))
zoo1.add_animal(Tiger("Rajah", 6))
zoo1.add_animal(Tiger("Shere Khan", 7))
zoo1.add_animal(Monkey("George", 3))

print("Before Feeding:")
zoo1.print_all_info()

zoo1.feed_all_animals()

print("\nAfter Feeding:")
zoo1.print_all_info()