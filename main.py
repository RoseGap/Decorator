import os
from datetime import datetime, date

def logger(path):
    def __logger(old_function):
        def new_function(*args, **kwargs):
            call_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            result = old_function(*args, **kwargs)

            with open(path, 'a', encoding='utf-8') as log_file:
                log_file.write(f'{call_time} - Функция: {old_function.__name__}\n')
                log_file.write(f'  Аргументы: args={args}, kwargs={kwargs}\n')
                log_file.write(f'  Возвращаемое значение: {result}\n')
                log_file.write('-' * 50 + '\n')

            return result

        return new_function

    return __logger

@logger('salary.log')
def calculate_salary():
# Расчет ЗП
    salary = float(input("Введите зарплату: "))
    print(f"Зарплата: {salary}")
    return salary


@logger('people.log')
def get_employees():
# Сотрудники
    peoples = int(input('Введите количество сотрудников: '))
    print('В организации', peoples, 'сотрудников')
    return peoples


if __name__ == '__main__':
    print(f"Сегодня: {date.today()}")
    print("-" * 40)

    get_employees()
    calculate_salary()
    print("-" * 40)
    print("Логи записаны в файлы: salary.log и people.log")