def is_balanced(expression: str) -> bool:
    stack = []

    brackets = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in expression:
        if char in brackets.values():  # відкриваючі дужки
            stack.append(char)

        elif char in brackets:  # закриваючі дужки
            if not stack:
                return False

            last_open = stack.pop()
            if brackets[char] != last_open:
                return False

    return len(stack) == 0


# Тестові приклади
tests = [
    "( ){[ 1 ]( 1 + 3 )( ){ }}",
    "( 23 ( 2 - 3);",
    "( 11 }"
]

for test in tests:
    result = is_balanced(test)
    print(f"{test}: {'Симетрично' if result else 'Несиметрично'}")