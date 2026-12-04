import re

pattern = r"^(?:\(\+?38\)|\+?38)?[ -]?0[569]\d[ -]?\d{3}[ -]?\d{2}[ -]?\d{2}$"

def validate_phone_number(*numbers):
    for number in numbers:
        if re.match(pattern, number):
            print(f"Valid: {number}")
        else:
            print(f"Invalid: {number}")


validate_phone_number("+38 067 123 45 67", "(+38)-050-123-45-67", "(38)0931234567", "063 123 45 67", "0561234567", "+38 073 123 45 67", "+38 067 123 45 678")
