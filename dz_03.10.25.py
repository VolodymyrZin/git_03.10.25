# task 1
"""
Задача - надрукувати табличку множення на задане число, але
лише до максимального значення для добутку - 25.
Код майже готовий, треба знайти помилки та випраавити\доповнити.
"""

number = 6
def multiplication_table(number):
    """
    Function creates multiplication table
    :param number:
    :return:
    """
    multiplier = 1
    while number * multiplier <= 25:
        result = number * multiplier
        print(f'{number} x {multiplier} = {result}')
        multiplier += 1

multiplication_table(number)
print('_' * 80)


# task 2
"""  Написати функцію, яка обчислює суму двох чисел.
"""
number1 = 10
number2 = 20
def sum_of_two_numbers(number1, number2):
    '''
    Function creates sum of two given numbers
    :param number1:
    :param number2:
    :return:
    '''
    result = number1 + number2
    return result
result = sum_of_two_numbers(number1, number2)
print(f'{result}')
print('_'*80)

# task 3
"""  Написати функцію, яка розрахує середнє арифметичне списку чисел.
"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def arithmetic_mean_of_list(numbers):
    """
    Function creates arithmetic mean given a list of numbers
    :param numbers:
    :return:
    """
    mean = sum(numbers) / len(numbers)
    return mean
average = arithmetic_mean_of_list(numbers)
print(f'{average}')
print('_'*80)

# task 4
"""  Написати функцію, яка приймає рядок та повертає його у зворотному порядку.
"""
string = 'qwerty'
def reversed_string(string):
    '''
    Function creates reversed string from given string
    :param string:
    :return:
    '''

    return string[::-1]
result = reversed_string(string)
print(f'{result}')
print('_'*80)

# task 5
"""  Написати функцію, яка приймає список слів та повертає найдовше слово у списку.
"""
list_of_words = ['яка', 'приймає', 'два', 'рядки', 'та', 'повертає', 'індекс']
def longest_word(list_of_words):
    """
    Function creates longest word from given list of words
    :param list_of_words:
    :return:
    """

    return max(list_of_words, key=len)
result = longest_word(list_of_words)
print(f'{result}')
print('_'*80)

# task 6
"""  Написати функцію, яка приймає два рядки та повертає індекс першого входження другого рядка
у перший рядок, якщо другий рядок є підрядком першого рядка, та -1, якщо другий рядок
не є підрядком першого рядка."""

str1 = "Hello, world!"
str2 = "world"
def find_substring(str1, str2):
    """
    Function creates substring from given string
    :param str1:
    :param str2:
    :return:
    """

    position = (str1.find(str2))
    return position
result = find_substring(str1, str2)
print(f'{result}')

str1 = "The quick brown fox jumps over the lazy dog"
str2 = "cat"
result = find_substring(str1, str2)
print(f'{result}')
print('_'*80)

# task 7
# Є list з даними lst1 = ['1', '2', 3, True, 'False', 5, '6', 7, 8, 'Python', 9, 0,
# 'Lorem Ipsum']. Напишіть function, якa сформує новий list (наприклад lst2), який містить лише
# змінні типу стрінг, які присутні в lst1. Данні в лісті можуть бути будь якими

lst1 = ['1', '2', 3, True, 'False', 5, '6', 7, 8, 'Python', 9, 0, 'Lorem Ipsum']
def lst_string(lst1):
    """
    Function creates lst from given list
    :param lst1:
    :return:
    """

    lst2 = [item for item in lst1 if isinstance(item, str)]
    return lst2
result = lst_string(lst1)
print(f'{result}')
print('_'*80)

# task 8
# Порахувати кількість унікальних символів в строці. Якщо їх більше 10 - вивести в консоль
# True, інакше - False. Строку отримати за допомогою функції input()
string = input("Напишіть рядок: ")
def unique_symbols(string):
    """
    Function creates unique symbols from given string
    :param string:
    :return:
    """

    return len(set(string)) > 10
result = unique_symbols(string)
print(f'{result}')
print('_'*80)

# task 9
# Є лист з числами, порахуйте суму усіх ПАРНИХ чисел в цьому листі
list = [7, 9, 12, 13, 2, 6, 9, 5]
def even_numbers_sum(list):
    """
    Function creates even number sum from given list
    :param list:
    :return:
    """

    list2 = []
    for item in list:
        if item % 2 == 0:
            list2.append(item)
    return sum(list2)
result = even_numbers_sum(list)
print(f'{result}')
print('_'*80)


# task 10
price = 20.08
discount = 15
def total_price(price, discount):
    """
    Function creates total price from given price and discount from given price
    :param price:
    :param discount:
    :return::
    """

    return round(price - ((price * discount) / 100), 2)
result = total_price(price, discount)
print(f'{result}')
