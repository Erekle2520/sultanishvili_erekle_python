def is_prime(number):
    if number < 2:
        return False

    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1

    return True


if __name__ == "__main__":
    for number in (1, 2, 9, 17, 25, 97):
        print(f"{number}: {is_prime(number)}")
