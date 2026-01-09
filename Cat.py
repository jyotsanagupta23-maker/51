class cat:
    # Class attribute
    species = "cat"

    # Instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

# Instantiate the Parrot class
kitty = cat("Kitty", 5) 
pom = cat("Pom", 3)

# Access class attributes
print("Kitty is a {}".format(kitty.__class__.species))
print("Pom is also a {}".format(pom.__class__.species))

# Access instance attributes
print("{} is {} years old".format(kitty.name, kitty.age))
print("{} is {} years old".format(pom.name, pom.age))