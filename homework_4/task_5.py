import math
import random


def estimate_pi(n):
    counter = 0

    for _ in range(n):
        a = random.random()
        b = random.random()
        while a == 0:
            a = random.random()
        while b == 0:
            b = random.random()

        if math.sqrt(a ** 2 + b ** 2) <= 1:
            counter += 1

    result = 4 * counter / n
    print(result)
    return result


if __name__ == "__main__":
    for n in (10, 1000, 100000, 10000000):
        print(f"n = {n}")
        estimate_pi(n)

# შემთხვევითი წერტილები ერთეულოვან კვადრატშია. პირობას აკმაყოფილებენ
# ისინი, რომლებიც ერთეულოვანი წრის მეოთხედში ხვდებიან. ამ მეოთხედის
# ფართობი π/4-ია, კვადრატის კი 1, ამიტომ counter / n უახლოვდება π/4-ს.
# მეტ წერტილზე შეფასება ჩვეულებრივ უფრო სტაბილურია, თუმცა კონკრეტულ
# გაშვებაში შედეგი ყოველი გაზრდისას აუცილებლობით არ უმჯობესდება.
