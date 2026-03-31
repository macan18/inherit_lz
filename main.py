from animal import Dog

def main():
    print('--- Формирование объекта собаки ---')
    name = input('Укажите имя собаки: ')
    age = int(input('Укажите возраст собаки: '))
    species = input('Укажите вид собаки: ')
    breed = input('Укажите породу: ')
    guard_status = input('Укажите статус охраны (да/нет): ')

    dog = Dog(name, age, species, breed, guard_status)

    print()
    dog.info()
    dog.make_sound()
    dog.guard_house()

if __name__ == '__main__':
    main()