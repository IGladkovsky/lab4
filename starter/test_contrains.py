"""Скрипт намеренно нарушает CHECK-ограничения и показывает отказ БД."""
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError
from db import engine


def show_current_state():
    print("=== Текущее состояние данных ===")
    with engine.connect() as conn:
        row = conn.execute(text("SELECT id, balance FROM users LIMIT 1")).first()
        print(f"  Пользователь id={row[0]}, balance={row[1]}")

        row = conn.execute(text("SELECT id, stock FROM products LIMIT 1")).first()
        print(f"  Товар id={row[0]}, stock={row[1]}")
    print()


def test_negative_balance():
    print("Тест 1: UPDATE users SET balance = -100")
    try:
        with engine.begin() as conn:
            conn.execute(text("UPDATE users SET balance = -100 WHERE id = 1"))
        print("ОШИБКА: БД пропустила отрицательный баланс!")
    except IntegrityError as e:
        print(f"БД отклонила операцию")
        print(f"Сообщение: {e.orig}")
    print()


def test_negative_stock():
    print("Тест 2: UPDATE products SET stock = -5")
    try:
        with engine.begin() as conn:
            conn.execute(text("UPDATE products SET stock = -5 WHERE id = 1"))
        print("ОШИБКА: БД пропустила отрицательный остаток!")
    except IntegrityError as e:
        print(f"БД отклонила операцию")
        print(f"Сообщение: {e.orig}")
    print()


def test_data_after_rollback():
    """Проверяет, что данные не изменились после откатов."""
    print("Тест 3: Состояние данных после откатов")
    with engine.connect() as conn:
        balance = conn.execute(text("SELECT balance FROM users WHERE id = 1")).scalar()
        stock = conn.execute(text("SELECT stock FROM products WHERE id = 1")).scalar()
        print(f"  Пользователь balance = {balance}")
        print(f"  Товар stock = {stock}")

        if balance >= 0 and stock >= 0:
            print("Данные остались корректными")
        else:
            print("ОШИБКА: данные повреждены!")
    print()


if __name__ == "__main__":
    show_current_state()
    test_negative_balance()
    test_negative_stock()
    test_data_after_rollback()