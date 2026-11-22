def pattern(n):
    if n == 0:
        return

    print("*" * n)
    pattern(n - 1)

pattern(5)

#OR

def pattern(n):
    if n == 0:
        return

    print(" " * (5 - n) + "*" * n)
    pattern(n - 1)

pattern(5)