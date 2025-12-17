def f(x, y=5, *args):
    return x + y + sum(args)
print(f(2, 3, 4, 5))