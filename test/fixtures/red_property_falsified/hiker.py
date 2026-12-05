DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"

def to_digits(n: int, base: int) -> str:
    '''Returns n written in the given base, as a string of digits.'''
    digits = ""
    while True:
        n, d = divmod(n, base)
        digits = DIGITS[d] + digits
        if n == 0:
            return digits

def answer(base: int) -> str:
    '''Returns the answer written in the given base.'''
    return to_digits(6 * 9, base)
