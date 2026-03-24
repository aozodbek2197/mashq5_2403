# 10-mashq
class Car:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self._speed = 0
        self.set_speed(speed)

    def set_speed(self, value):
        if 0 <= value <= 300:
            self._speed = value
        else:
            raise ValueError("Speed must be between 0 and 300 km/h")

    def get_speed(self):
        return self._speed

car1 = Car("Tesla", 250)
print(f"{car1.brand}: {car1.get_speed()} km/h")

car2 = Car("BMW")
car2.set_speed(180)
print(f"{car2.brand}: {car2.get_speed()} km/h")

try:
    car1.set_speed(350)
except ValueError as e:
    print(e)
# 11-mashq
class Product:
    def __init__(self, name, price=0):
        self.name = name
        self._price = 0
        self.set_price(price)

    def set_price(self, value):
        if value > 0:
            self._price = value
        else:
            raise ValueError("Price must be greater than 0")

    def get_price(self):
        return self._price


p1 = Product("Laptop", 15000000)
print(f"{p1.name}: {p1.get_price():,} so'm")

p2 = Product("Mouse")
p2.set_price(450000)
print(f"{p2.name}: {p2.get_price():,} so'm")

try:
    p2.set_price(-10000)
except ValueError as e:
    print(e)
# 12-mashq
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" in value:
            self._email = value
        else:
            raise ValueError("Email must contain '@' symbol")


try:
    user1 = User("aziz", "aziz@gmail.com")
    print(f"Username: {user1.username}, Email: {user1.email}")

    user2 = User("sardor", "sardor@company.uz")
    print(f"Username: {user2.username}, Email: {user2.email}")

    user3 = User("vali", "valigmail.com")
except ValueError as e:
    print(e)
