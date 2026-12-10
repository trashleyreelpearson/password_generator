import secrets
import string


def generate_password(length=12):
    """Генерирует случайный пароль.

    Пароль содержит минимум одну заглавную букву, одну строчную букву,
    одну цифру и один специальный символ.

    Параметры:
        length (int): длина пароля (не меньше 4), по умолчанию 12.

    Возвращает:
        str: сгенерированный пароль.

    Исключения:
        ValueError: если length меньше 4.
    """
    if length < 4:
        raise ValueError("Длина пароля должна быть не меньше 4 символов")

    # Наборы символов
    upper = string.ascii_uppercase
    lower = string.ascii_lowercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+"

    # Гарантируем минимум по одному символу из каждой категории
    password = [
        secrets.choice(upper),
        secrets.choice(lower),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    # Остальные символы выбираем из общего набора
    all_chars = upper + lower + digits + symbols
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # Перемешиваем, чтобы обязательные символы не стояли в начале
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    print("Пароль (12 символов):", generate_password())
    print("Пароль (16 символов):", generate_password(16))
