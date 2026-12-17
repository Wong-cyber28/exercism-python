def square(number):
    if number > 0 and number <= 64:
        return 2 ** (number - 1)
    else:
        raise ValueError("square must be between 1 and 64")


def total():
    a = 0
    for i in range (64):
        a += 2 ** i
    return a
        
