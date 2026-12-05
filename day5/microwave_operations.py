class FancyMicroWave:
    def __init__(self, buttons):
        self.buttons = [self.parse_button(text) for text in buttons]

    @staticmethod
    def parse_button(text):
        if text == 'oct':
            return to_octal
        if text == 'bksp':
            return backspace
        if text.startswith('*'):
            return multiply_by(int(text[1:]))
        if text.startswith('/'):
            return divide_by(int(text[1:]))
        if '->' in text:
            old_digit, new_digit = text.split('->')
            return replace_digit(old_digit, new_digit)
        return append_digit(text)


def append_digit(digit):
    return lambda value: int(str(value) + str(digit))

def multiply_by(factor):
    return lambda value: value * factor

def divide_by(divisor):
    return lambda value: value // divisor

def replace_digit(old_digit, new_digit):
    return lambda value: int(str(value).replace(str(old_digit), str(new_digit)))

def to_octal(value):
    return int(format(value, 'o'))

def backspace(value):
    return value // 10