import math
import numpy as np
import matplotlib.pyplot as plt

#функция F(x1, x2)
def F(x1, x2):
    F1 = math.sin(0.5 * x1 + x2) - 1.2 * x1 - 1
    F2 = x1**2 + x2**2 - 1
    return np.array([F1, F2])

#якоби
def J(x1, x2):
    J11 = 0.5 * math.cos(0.5 * x1 + x2) - 1.2
    J12 = math.cos(0.5 * x1 + x2)
    J21 = 2 * x1
    J22 = 2 * x2
    return np.array([[J11, J12], [J21, J22]])

def newton_method(x0, e, max_iter=100):
    x = np.array(x0, dtype=float)
    #количество знаков после запятой
    precision = math.ceil(-math.log10(e))
    fmt = f".{precision}f"
    print("\nМетод Ньютона")

    print(f"{'k':<5}{'x1':<15}{'x2':<15}{'F1':<15}{'F2':<15}{'J*F1':<15}{'J*F2':<15}{'Норма':<15}")
    print("-" * 100)

    prev_x = None

    for k in range(max_iter):
        Fvec = F(x[0], x[1])
        Jmat = J(x[0], x[1])
        J_inv = np.linalg.inv(Jmat)

        J_F12 = J_inv.dot(Fvec)
        x_new = x - J_F12

        if prev_x is None:
            norm_str = "-"
        else:
            norm = max(abs(x_new[0] - prev_x[0]), abs(x_new[1] - prev_x[1]))
            norm_str = format(norm, fmt)

        print(f"{k:<5}"
              f"{format(x[0], fmt):<15}{format(x[1], fmt):<15}"
              f"{format(Fvec[0], fmt):<15}{format(Fvec[1], fmt):<15}"
              f"{format(J_F12[0], fmt):<15}{format(J_F12[1], fmt):<15}"
              f"{norm_str:<15}")

        if prev_x is not None and norm <= e:
            x = x_new
            break

        prev_x = np.copy(x)
        x = x_new

    print("\nРезультат:")
    print(f"x1 = {format(x[0], fmt)},  x2 = {format(x[1], fmt)}")


#метод наискорейшего спуска
def grad_Phi_formula(x1, x2):
    F1 = math.sin(0.5 * x1 + x2) - 1.2 * x1 - 1
    F2 = x1**2 + x2**2 - 1
    cos_val = math.cos(0.5 * x1 + x2)
    dPhi_dx1 = 2 * F1 * (cos_val - 1.2) + F2 * (4 * x1)
    dPhi_dx2 = 2 * F1 * cos_val + F2 * (4 * x2)
    return np.array([dPhi_dx1, dPhi_dx2])

def spusk_method(x0, e, alpha=0.19, max_iter=100):
    x = np.array(x0, dtype=float)
    precision = math.ceil(-math.log10(e))
    fmt = f".{precision}f"

    print("\nМетод наискорейшего спуска")
    print(f"a = {alpha}")
    print(f"Начальное приближение: x1 = {x[0]}, x2 = {x[1]}")

    print(f"{'k':<5}{'x1':<15}{'x2':<15}{'Φ\'x1':<15}{'Φ\'x2':<15}{'Норма':<15}")
    print("-" * 90)

    for k in range(max_iter):
        grad = grad_Phi_formula(x[0], x[1])
        x_new = x - alpha * grad
        #вычисляем норму начиная с k=1
        if k == 0:
            norm_str = "-"
        else:
            norm = max(abs(x[0] - prev_x[0]), abs(x[1] - prev_x[1]))
            norm_str = format(norm, fmt)

        print(f"{k:<5}"
              f"{format(x[0], fmt):<15}{format(x[1], fmt):<15}"
              f"{format(grad[0], fmt):<15}{format(grad[1], fmt):<15}"
              f"{norm_str:<15}")

        if k != 0 and norm <= e:
            x = x_new
            break

        prev_x = x
        x = x_new

    print("\nРезультат:")
    print(f"x1 = {format(x[0], fmt)},  x2 = {format(x[1], fmt)}")

def graph():
    x1 = np.linspace(-1, 0, 400)

    #первая функция
    y1 = []
    for val in x1:
        expr = 1.2 * val + 1
        if abs(expr) <= 1:  # arcsin только для [-1, 1]
            y1.append(math.asin(expr) - 0.5 * val)
        else:
            y1.append(np.nan)
    y1 = np.array(y1)

    #вторая функция
    y2_plus = np.sqrt(1 - x1**2)
    y2_minus = -np.sqrt(1 - x1**2)

    plt.figure(figsize=(8, 6))
    plt.plot(x1, y1, label="x2 = arcsin(1.2x1 + 1) - 0.5x1", color="blue", linewidth=2)
    plt.plot(x1, y2_plus, label="x2 = + корень(1 - x1^2)", color="red", linewidth=2)
    plt.plot(x1, y2_minus, label="x2 = - корень(1 - x1^2)", color="green", linewidth=2)

    plt.title("График", fontsize=14)
    plt.xlabel("x1", fontsize=12)
    plt.ylabel("x2", fontsize=12)
    plt.grid(True)
    plt.legend()
    plt.show()

def main():
    x1 = float(input("Введите начальное приближение x1: "))
    x2 = float(input("Введите начальное приближение x2: "))
    e = float(input("Введите точность: "))

    newton_method([x1, x2], e)
    spusk_method([x1, x2], e)
    graph()

if __name__ == "__main__":
    main()
