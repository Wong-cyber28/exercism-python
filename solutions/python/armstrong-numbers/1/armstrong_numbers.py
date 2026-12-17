def is_armstrong_number(number):
    a=0
    i = len(str(number))
    for f in str(number):
        a += int(f) ** i

    if number == a:
        return True
    return False



    