
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")


class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors=None):
        super().__init__(restaurant_name, cuisine_type)
        self.__location = ""
        self.__working_hours = ""
        self.flavors = flavors if flavors is not None else []
        self.stick_ice_cream = []
        self.soft_ice_cream = []
        self.scoop_ice_cream = []

    @property
    def location(self):
        return self.__location

    @location.setter
    def location(self, value):
        self.__location = value

    @property
    def working_hours(self):
        return self.__working_hours

    @working_hours.setter
    def working_hours(self, value):
        self.__working_hours = value

    def add_flavor(self, flavor):
        if flavor not in self.flavors:
            self.flavors.append(flavor)
            print(f"Добавлен сорт: {flavor}")
        else:
            print(f"Сорт {flavor} уже есть")

    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            print(f"Удалён сорт: {flavor}")
        else:
            print(f"Сорт {flavor} не найден")

    def has_flavor(self, flavor):
        exists = flavor in self.flavors
        print(f"Сорт {flavor} {'есть' if exists else 'нет'} в наличии")
        return exists

    def display_flavors(self):
        print("Сорта мороженого:", ", ".join(self.flavors))

    def add_stick(self, flavor):
        self.stick_ice_cream.append(flavor)
        print(f"Мороженое на палочке '{flavor}' добавлено")

    def add_soft(self, flavor):
        self.soft_ice_cream.append(flavor)
        print(f"Мягкое мороженое '{flavor}' добавлено")

    def add_scoop(self, flavor):
        self.scoop_ice_cream.append(flavor)
        print(f"Шариковое мороженое '{flavor}' добавлено")

    def display_all_types(self):
        print("\n=== Все типы мороженого ===")
        print("На палочке:", self.stick_ice_cream)
        print("Мягкое:", self.soft_ice_cream)
        print("Шариковое:", self.scoop_ice_cream)


stand = IceCreamStand("Лакомка", "Десертная", ["Ванильное", "Шоколадное"])
stand.location = "ул. Пушкинская, 10"
stand.working_hours = "9:00–22:00"
print(f"Локация: {stand.location}, Часы работы: {stand.working_hours}")
stand.add_flavor("Клубничное")
stand.remove_flavor("Шоколадное")
stand.has_flavor("Ванильное")
stand.display_flavors()
stand.add_stick("Эскимо")
stand.add_soft("Пломбир мягкий")
stand.add_scoop("Сорбет")
stand.display_all_types()