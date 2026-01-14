"""
Вспомогательные функции
"""

import hashlib
import re
import secrets
import string
from datetime import datetime, timedelta
from typing import Optional, Tuple


def validate_currency_code(code: str) -> Tuple[bool, Optional[str]]:
    """
    Валидация кода валюты
    """
    if not isinstance(code, str):
        return False, "Код валюты должен быть строкой"

    code = code.strip().upper()

    if not code:
        return False, "Код валюты не может быть пустым"

    if len(code) < 2 or len(code) > 5:
        return False, "Код валюты должен содержать от 2 до 5 символов"

    if not re.match(r"^[A-Z0-9]+$", code):
        return False, "Код валюты должен содержать только буквы и цифры"

    return True, None


def validate_amount(amount: float) -> Tuple[bool, Optional[str]]:
    """
    Валидация суммы
    """
    if not isinstance(amount, (int, float)):
        return False, "Сумма должна быть числом"

    if amount <= 0:
        return False, "Сумма должна быть положительным числом"

    if amount > 1_000_000_000:  # 1 миллиард
        return False, "Сумма слишком большая"

    return True, None


def validate_username(username: str) -> Tuple[bool, Optional[str]]:
    """
    Валидация имени пользователя
    """
    if not isinstance(username, str):
        return False, "Имя пользователя должно быть строкой"

    username = username.strip()

    if not username:
        return False, "Имя пользователя не может быть пустым"

    if len(username) < 3:
        return False, "Имя пользователя должно содержать минимум 3 символа"

    if len(username) > 50:
        return False, "Имя пользователя слишком длинное"

    if not re.match(r"^[a-zA-Z0-9_\-\.]+$", username):
        return (
            False,
            "Имя пользователя может содержать только буквы, цифры, точку,"
            " дефис и подчеркивание",
        )

    return True, None


def validate_password(password: str) -> Tuple[bool, Optional[str]]:
    """
    Валидация пароля
    """
    if not isinstance(password, str):
        return False, "Пароль должен быть строкой"

    if len(password) < 4:
        return False, "Пароль должен содержать минимум 4 символа"

    if len(password) > 100:
        return False, "Пароль слишком длинный"

    return True, None


def generate_salt(length: int = 16) -> str:
    """
    Генерация соли (случайной строки) для хеширования пароля
    """
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def hash_password(password: str, salt: str) -> str:
    """
    Хеширование пароля с солью
    """
    return hashlib.sha256((password + salt).encode()).hexdigest()


def format_currency_amount(amount: float, currency_code: str) -> str:
    """
    Форматирование суммы валюты
    """
    # Определяем количество знаков после запятой в зависимости от валюты
    if currency_code in ["JPY", "KRW", "VND"]:
        # Валюты без копеек
        return f"{amount:,.0f} {currency_code}"
    elif currency_code in ["BTC", "ETH", "XRP"]:
        # Криптовалюты - больше знаков после запятой
        return f"{amount:,.8f} {currency_code}"
    else:
        # Обычные валюты - 2 знака после запятой
        return f"{amount:,.2f} {currency_code}"


def calculate_converted_amount(
    amount: float, from_currency: str, to_currency: str, exchange_rate: float
) -> float:
    """
    Расчет конвертированной суммы
    """
    return amount * exchange_rate


def is_data_fresh(updated_at: datetime, ttl_seconds: int) -> bool:
    """
    Проверка свежести данных
    """
    if not updated_at:
        return False

    # Приводим оба времени к offset-naive (без временной зоны)
    # или оба к offset-aware (с временной зоной)
    now = datetime.now()

    # Если updated_at имеет временную зону, а now - нет
    if updated_at.tzinfo is not None and now.tzinfo is None:
        # Приводим now к той же временной зоне (или к UTC)
        from datetime import timezone

        now = datetime.now(timezone.utc)

    # Если updated_at не имеет временной зоны, а now имеет
    if updated_at.tzinfo is None and now.tzinfo is not None:
        # Убираем временную зону у now
        now = datetime.now().replace(tzinfo=None)

    # Теперь оба времени в одном формате, можно сравнивать
    return (now - updated_at).total_seconds() < ttl_seconds
