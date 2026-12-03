from sys import argv

from task_2 import gcd


def lcm(a, b):
    return a * b // gcd(a, b)


def print_lcm(a, b):
    print(f"LCM of {a} and {b} is {lcm(a, b)}.")


if __name__ == "__main__":
    if "--demo" in argv:
        print_lcm(1000, 400)
        print_lcm(500, 50)
    else:
        a = int(input("Enter a: "))
        b = int(input("Enter b: "))
        print_lcm(a, b)
