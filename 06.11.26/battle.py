import requests


API = 'https://pokeapi.co/api/v2/pokemon'


def find_pokemon(name):
    try:
        response = requests.get(f'{API}/{name.lower()}', timeout=10)
        if response.status_code == 404:
            print('Покемон не найден.')
            return None
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        print('Ошибка подключения к PokeAPI.')
        return None


def show_pokemon(pokemon):
    print(f"\nИмя: {pokemon['name']}")
    print(f"Рост: {pokemon['height'] / 10} м")
    print(f"Вес: {pokemon['weight'] / 10} кг")
    types = [item['type']['name'] for item in pokemon['types']]
    print('Типы:', ', '.join(types))
    for item in pokemon['stats']:
        print(f"{item['stat']['name']}: {item['base_stat']}")


def battle(first, second):
    first_power = sum(item['base_stat'] for item in first['stats'])
    second_power = sum(item['base_stat'] for item in second['stats'])
    if first_power > second_power:
        print('Победитель:', first['name'])
    elif second_power > first_power:
        print('Победитель:', second['name'])
    else:
        print('Ничья!')


def main():
    team = {}
    while True:
        print('\n1. Добавить покемона')
        print('2. Удалить покемона')
        print('3. Показать команду')
        print('4. Найти покемона')
        print('5. Тренировочный бой')
        print('0. Выход')
        choice = input('Выберите действие: ')

        if choice == '1':
            name = input('Имя: ').strip().lower()
            pokemon = find_pokemon(name)
            if pokemon:
                name = pokemon['name']
                if name in team:
                    print('Покемон уже в команде.')
                else:
                    team[name] = pokemon
                    print('Покемон добавлен.')
        elif choice == '2':
            name = input('Имя: ').strip().lower()
            if team.pop(name, None):
                print('Покемон удалён.')
            else:
                print('Покемона нет в команде.')
        elif choice == '3':
            if not team:
                print('Команда пуста.')
            for pokemon in team.values():
                show_pokemon(pokemon)
        elif choice == '4':
            pokemon = find_pokemon(input('Имя: ').strip())
            if pokemon:
                show_pokemon(pokemon)
        elif choice == '5':
            first = input('Первый покемон: ').strip().lower()
            second = input('Второй покемон: ').strip().lower()
            if first == second or first not in team or second not in team:
                print('Выберите двух разных покемонов из команды.')
            else:
                battle(team[first], team[second])
        elif choice == '0':
            break
        else:
            print('Неизвестная команда.')


if __name__ == '__main__':
    main()
