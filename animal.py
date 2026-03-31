# Задание №1


class Animal:
    def __init__(self, name, age, species):      # атрибуты  
        self.name = name
        self.age = age
        self.species = species

    def make_sound(self):                       # методы
        print('Производит звук')

    def info(self):
        print('Кличка: ', self.name)
        print('Возраст: ', self.age)
        print('Тип животного: ', self.species)

    def __del__(self):                          # деструктор
        print('----Экземпляр удалён----')


# дочерний класс
class Dog(Animal):
    def __init__(self, name, age, species, breed, guard_status):
        super().__init__(name, age, species)        # вызываем конструктор родительского класса 
        self.breed = breed
        self.guard_status = guard_status

    def info(self):
        print('----', 'Сведения о собаке', '----')
        super().info()
        print('Порода: ', self.breed)
        print('Режим охраны: ', self.guard_status)

    def guard_house(self):
        print('-Что делает собака?')
        if self.guard_status == 'да':
            print('-Охраняет жилище')
        elif self.guard_status == 'нет':
            print('-Находится на отдыхе')
        else:
            print('Указан некорректный статус охраны')