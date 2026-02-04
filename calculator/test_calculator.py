from pkg.calculator import Calculator

calculator = Calculator()

test_cases = [
    ("3 + 7 * 2", 17.0),
    ("10 / 2 + 3", 8.0),
    ("5 * 2 - 3", 7.0),
    ("10 - 4 / 2", 8.0),
    ("2 + 3 * 4 - 1", 13.0),
    ("10 / 5 * 2", 4.0),
    ("10 * 2 / 5", 4.0),
    ("1 + 2 + 3", 6.0),
    ("10 - 5 - 2", 3.0),
]

for expression, expected_result in test_cases:
    result = calculator.evaluate(expression)
    assert result == expected_result, f"Expression: {expression}, Expected: {expected_result}, Got: {result}"
    print(f"Test passed for '{expression}'. Result: {result}")

print("All tests passed!")
