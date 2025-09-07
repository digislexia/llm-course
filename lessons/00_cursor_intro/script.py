#!/usr/bin/env python3
"""
Урок 00: Знакомство с Cursor IDE
Практическая работа с функцией вычисления площади круга

Этот скрипт демонстрирует:
1. Создание функции с помощью автодополнения Cursor
2. Добавление документации (docstring)
3. Обработка ошибок
4. Тестирование функции
5. Взаимодействие с пользователем

Автор: Курс "Прикладное применение LLM"
"""

import math
import sys
from typing import Union


def calculate_area_circle(radius: Union[int, float]) -> float:
    """
    Вычисляет площадь круга по радиусу.
    
    Эта функция демонстрирует основы работы с Cursor IDE:
    - Автодополнение при импорте модулей (math)
    - Подсказки типов (type hints) 
    - Обработка исключений
    
    Args:
        radius (Union[int, float]): Радиус круга (должен быть положительным)
    
    Returns:
        float: Площадь круга, вычисленная по формуле π * r²
    
    Raises:
        ValueError: Если радиус отрицательный или равен нулю
        TypeError: Если радиус не является числом
    
    Examples:
        >>> calculate_area_circle(1)
        3.141592653589793
        >>> calculate_area_circle(2.5)
        19.634954084936208
        >>> calculate_area_circle(-1)
        Traceback (most recent call last):
        ...
        ValueError: Радиус должен быть положительным числом
    """
    # Проверяем тип входного параметра
    if not isinstance(radius, (int, float)):
        raise TypeError(f"Радиус должен быть числом, получено: {type(radius).__name__}")
    
    # Проверяем, что радиус положительный
    if radius <= 0:
        raise ValueError("Радиус должен быть положительным числом")
    
    # Вычисляем площадь по формуле π * r²
    area = math.pi * radius ** 2
    return area


def run_automated_tests() -> bool:
    """
    Запускает автоматические тесты для функции calculate_area_circle.
    
    Этот метод демонстрирует:
    - Создание тестов с помощью Cursor Chat
    - Обработку различных случаев (нормальные значения, исключения)
    - Простое логирование результатов
    
    Returns:
        bool: True если все тесты прошли, False если есть ошибки
    """
    print("🧪 Запуск автоматических тестов...")
    print("-" * 50)
    
    test_cases = [
        # (описание, радиус, ожидаемый_результат, ожидаемое_исключение)
        ("Единичный радиус", 1, math.pi, None),
        ("Радиус 2.5", 2.5, math.pi * 2.5 ** 2, None),
        ("Большой радиус", 10, math.pi * 100, None),
        ("Отрицательный радиус", -1, None, ValueError),
        ("Нулевой радиус", 0, None, ValueError),
        ("Строка вместо числа", "abc", None, TypeError),
    ]
    
    passed_tests = 0
    total_tests = len(test_cases)
    
    for i, (description, radius, expected_result, expected_exception) in enumerate(test_cases, 1):
        try:
            result = calculate_area_circle(radius)
            
            if expected_exception:
                print(f"❌ Тест {i}: {description} - ожидалось исключение {expected_exception.__name__}")
            elif abs(result - expected_result) < 1e-10:  # Сравниваем с учётом погрешности float
                print(f"✅ Тест {i}: {description} - ПРОШЁЛ")
                passed_tests += 1
            else:
                print(f"❌ Тест {i}: {description} - ожидалось {expected_result}, получено {result}")
                
        except Exception as e:
            if expected_exception and isinstance(e, expected_exception):
                print(f"✅ Тест {i}: {description} - ПРОШЁЛ (корректно выброшено {type(e).__name__})")
                passed_tests += 1
            else:
                print(f"❌ Тест {i}: {description} - неожиданная ошибка: {type(e).__name__}: {e}")
    
    print("-" * 50)
    print(f"📊 Результат: {passed_tests}/{total_tests} тестов прошли")
    print()
    
    return passed_tests == total_tests


def interactive_demo():
    """
    Интерактивная демонстрация функции calculate_area_circle.
    
    Позволяет пользователю вводить различные значения радиуса
    и наблюдать результаты вычисления площади.
    """
    print("🎯 Интерактивная демонстрация вычисления площади круга")
    print("-" * 55)
    print("Введите радиус круга (или 'exit' для выхода)")
    print()
    
    while True:
        try:
            user_input = input("Радиус: ").strip()
            
            # Проверяем команду выхода
            if user_input.lower() in ['exit', 'quit', 'выход']:
                print("👋 До свидания!")
                break
                
            # Пытаемся преобразовать в число
            radius = float(user_input)
            
            # Вычисляем площадь
            area = calculate_area_circle(radius)
            
            # Выводим результат в красивом формате
            print(f"📐 Площадь круга с радиусом {radius}: {area:.6f}")
            print(f"   (это примерно {area:.2f} квадратных единиц)")
            print()
            
        except ValueError as e:
            if "could not convert" in str(e):
                print("❌ Ошибка: введите корректное число")
            else:
                print(f"❌ Ошибка: {e}")
            print()
            
        except TypeError as e:
            print(f"❌ Ошибка типа: {e}")
            print()
            
        except Exception as e:
            print(f"❌ Неожиданная ошибка: {type(e).__name__}: {e}")
            print()


def demonstrate_cursor_features():
    """
    Демонстрирует возможности Cursor IDE на примере этого кода.
    
    Эта функция показывает, как можно использовать Cursor Chat
    для анализа и улучшения кода.
    """
    print("💡 Демонстрация возможностей Cursor IDE")
    print("-" * 45)
    print()
    print("Этот код демонстрирует следующие возможности Cursor:")
    print()
    print("1. 🚀 Автодополнение:")
    print("   - При вводе 'import ma' → предложение 'import math'")
    print("   - Автоматическое предложение методов и переменных")
    print("   - Подсказки параметров функций")
    print()
    print("2. 💬 Cursor Chat (Ctrl+L):")
    print("   - 'Объясни этот код простыми словами'")
    print("   - 'Предложи 2 улучшения для функции'")
    print("   - 'Сгенерируй тесты для функции calculate_area_circle'")
    print("   - 'Добавь обработку ошибок'")
    print("   - 'Создай документацию в формате docstring'")
    print()
    print("3. 🔧 Рефакторинг:")
    print("   - 'Сократи код, сохранив функциональность'")
    print("   - 'Улучши читаемость кода'")
    print("   - 'Приведи код к стандарту PEP 8'")
    print()
    print("4. 📊 Анализ:")
    print("   - 'Найди потенциальные баги в коде'")
    print("   - 'Оцени сложность алгоритма'")
    print("   - 'Предложи альтернативные реализации'")
    print()


def main():
    """
    Главная функция программы.
    
    Демонстрирует полный цикл работы с Cursor IDE:
    1. Автоматические тесты
    2. Демонстрация возможностей
    3. Интерактивная работа с пользователем
    """
    print("=" * 60)
    print("    УРОК 00: ЗНАКОМСТВО С CURSOR IDE")
    print("    Практическая работа с функцией площади круга")
    print("=" * 60)
    print()
    
    # Запускаем автоматические тесты
    tests_passed = run_automated_tests()
    
    if not tests_passed:
        print("⚠️  Некоторые тесты не прошли. Рекомендуется исправить код.")
        print()
    
    # Показываем возможности Cursor
    demonstrate_cursor_features()
    
    # Предлагаем интерактивную демонстрацию
    print("Хотите попробовать интерактивную демонстрацию? (y/n): ", end="")
    
    try:
        choice = input().strip().lower()
        if choice in ['y', 'yes', 'да', 'д']:
            print()
            interactive_demo()
        else:
            print("👍 Отлично! Вы изучили основы работы с Cursor IDE.")
            
    except KeyboardInterrupt:
        print("\n\n👋 Программа завершена пользователем.")
    except Exception as e:
        print(f"\n❌ Ошибка: {e}")
    
    print()
    print("🎓 Урок завершён! Теперь вы знаете основы работы с Cursor IDE.")
    print("📚 Следующий урок: Введение в LLM")


if __name__ == "__main__":
    main()
