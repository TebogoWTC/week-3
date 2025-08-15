def get_fraction():
    while True:
        try:
            fraction = input("Fraction:")
            x , y = map(int, fraction.split('/'))
            if x > y or y == 0:
                continue
            return x , y
        except (ValueError, ZeroDivisionError):
            pass

        