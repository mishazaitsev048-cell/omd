import sys
from time import strftime
from typing import Any, Callable
import functools


# Задача 1. Подменим метод write у объекта sys.stdout на такую функцию,
# которая перед каждым вызовом оригинальной функции записи данных в stdout
# допечатывает к тексту текущую метку времени.

def demonstrate_timed_write() -> None:
    """Демонстрирует подмену метода write."""
    original_write = sys.stdout.write

    def my_write(string_text: str) -> int:
        """Записывает текст с временной меткой."""
        if string_text == '\n':
            return original_write(string_text)
        return original_write(
            '[' + strftime('%Y-%m-%d %H:%M:%S') + ']' + ': ' + string_text)

    sys.stdout.write = my_write  # type: ignore[method-assign]
    try:
        print('1, 2, 3')
    finally:
        sys.stdout.write = original_write  # type: ignore[method-assign]


# Задача 2. Упакуйте только что написанный код в декторатор.
# Весь вывод фукнции должен быть помечен временными метками так,
# как видно выше.


def timed_output(function: Callable) -> Callable:
    """Добавляет временные метки к выводу декорируемой функции."""

    @functools.wraps(function)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        original_write = sys.stdout.write

        # Логика my_write повторяется
        # для самодостаточности кода к каждому заданию.
        def my_write(string_text: str) -> int:
            """Записывает текст в stdout с временной меткой."""
            if string_text == '\n':
                return original_write(string_text)
            result = original_write(
                '[' + strftime('%Y-%m-%d %H:%M:%S') + ']' + ': ' + string_text)
            return result

        sys.stdout.write = my_write  # type: ignore[method-assign]
        try:
            result = function(*args, **kwargs)
        finally:
            sys.stdout.write = original_write  # type: ignore[method-assign]
        return result
    return wrapper


@timed_output
def print_greeting(name: str) -> None:
    """Выводит приветствие пользователя."""
    print(f'Hello, {name}!')


# Задача 3.
# Напишите декторатор, который будет перенаправлять вывод фукнции в файл.
# Подсказка: вы можете заменить объект sys.stdout
# каким-нибудь другим объектом.

def redirect_output(filepath: str) -> Callable:
    """Перенаправляет вывод декорируемой функции в файл."""
    def decorator(function: Callable) -> Callable:
        """Оборачивает функцию для перенаправления её вывода в файл."""

        @functools.wraps(function)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            original_stdout = sys.stdout
            file = open(filepath, 'w', encoding='utf-8')
            sys.stdout = file
            try:
                result = function(*args, **kwargs)
            finally:
                sys.stdout = original_stdout
                file.close()
            return result
        return wrapper
    return decorator


@redirect_output('./function_output.txt')
def calculate() -> None:
    """Выводит числа от 1 до 19 в степенях от 1 до 4."""
    for power in range(1, 5):
        for num in range(1, 20):
            print(num ** power, end=' ')
        print()


if __name__ == '__main__':

    # Задание 1
    demonstrate_timed_write()

    # Задание 2
    print_greeting('Nikita')

    # Задание 3
    calculate()
    with open('function_output.txt', encoding='utf-8') as file:
        print(file.read())
