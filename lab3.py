import math
import matplotlib.pyplot as plt

def f(x):
    return 1.5 - 0.4 * math.sqrt(x ** 3) - 0.5 * math.log(x)


def secant_method(x0, x1, e):
    #количество знаков после запятой
    precision = abs(int(round(math.log10(e))))
    fmt = f".{precision}f"

    print(f"{'k':<5}{'xk':<15}{'f(xk)':<15}{'|xk - xk-1|':<15}")
    print("-" * 50)

    #первая строка k=0
    print(f"{0:<5}{format(x0, fmt):<15}{format(f(x0), fmt):<15}{'-':<15}")

    #вторая строка k=1
    diff1 = abs(x1 - x0)
    print(f"{1:<5}{format(x1, fmt):<15}{format(f(x1), fmt):<15}{format(diff1, fmt):<15}")

    iteration = 2
    while True:
        f_x0 = f(x0)
        f_x1 = f(x1)

        #формула
        x2 = x1 - f_x1 * (x0 - x1) / (f_x0 - f_x1)

        diff2 = abs(x2 - x1)
        print(f"{iteration:<5}{format(x2, fmt):<15}{format(f(x2), fmt):<15}{format(diff2, fmt):<15}")

        if diff2 < e:
            break

        x0, x1 = x1, x2
        iteration += 1

    print("\nКорень уравнения:", format(x2, fmt))
    return 0 


if __name__ == "__main__":
    x0 = float(input("Введите начальное приближение: "))
    x1 = float(input("Введите второе приближение: "))
    e = float(input("Введите точность: "))

    X = [i / 10 for i in range(1, 100)]
    Y = [f(x) for x in X]

    secant_method(x0, x1, e)

    plt.figure(figsize=(8, 5))
    plt.axhline(0, color='black', linewidth=1)
    plt.plot(X, Y, label='f(x)', color='blue')
    plt.scatter([x0, x1], [f(x0), f(x1)], color='red', label='Начальные приближения')
    plt.title('График функции f(x)')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.legend()
    plt.grid(True)
    plt.show()