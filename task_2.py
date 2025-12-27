from collections import deque


def is_palindrome(text: str) -> bool:
    # Прибираємо пробіли та знижуємо регістр
    cleaned_text = text.replace(" ", "").lower()

    char_deque = deque(cleaned_text)

    while len(char_deque) > 1:
        left = char_deque.popleft()
        right = char_deque.pop()

        if left != right:
            return False

    return True


# Приклади використання
tests = [
    "А роза упала на лапу Азора",
    "Level",
    "Python",
    "Never odd or even",
    "12321",
    "12345"
]

for test in tests:
    result = is_palindrome(test)
    print(f"'{test}' → {'Паліндром' if result else 'Не паліндром'}")