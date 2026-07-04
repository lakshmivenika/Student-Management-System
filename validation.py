def get_positive_integer(message):
    while True:
        try:
            value = int(input(message))
            if value > 0:
                return value
            print("Value must be greater than 0.")
        except ValueError:
            print("Please enter a valid number.")

def get_non_empty_string(message):
    while True:
        value = input(message).strip()

        if value != "":
            return value

        print("This field cannot be empty.")

def get_valid_cgpa(message):
    while True:
        try:
            value = float(input(message))

            if 0 <= value <= 10:
                return value

            print("CGPA must be between 0 and 10.")

        except ValueError:
            print("Please enter a valid CGPA.")
            