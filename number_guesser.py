import random
print('Добро пожаловать в числовую угадайку')

def is_valid(user_input):
    if not user_input.isdigit():
        return False
    n = int(user_input)
    return 1 <= n <= 100


while True:
    while True:
        n_input = input('Введите правую границу случайного числа от 1 до n <= 100: ')
        if is_valid(n_input):
            max_num = int(n_input)
            break
    num = random.randint(1, max_num)
    print(f"Я загадал число от 1 до {max_num}. Попробуйте угадать!")

    count = 0
    while True:
        number = input(f'Введите число от 1 до {max_num}: ')
        if is_valid(number):
            number_int = int(number)
            if number_int <= max_num:
                count += 1
                if number_int < num:
                    print('Ваше число меньше загаданного, попробуйте еще разок')
                elif number_int > num:
                    print('Ваше число больше загаданного, попробуйте еще разок')
                else:
                    print(f'Вы угадали, поздравляем!, Сделанных попыток {count}')
                    break
            else:
                print(f'А может быть все-таки введем целое число от 1 до {max_num}!?')
        else:
            print(f'А может быть все-таки введем целое число от 1 до {max_num}!?')

    while True:
        play_again = input('Хотите сыграть еще раз? (y/n): ').lower()
        if play_again in ('y', 'n'):
            break
        print('Пожалуйста введите "y" или "n"')
    if play_again == 'n':
        print('Спасибо за игру! До новых встреч!')
        break
    print()

