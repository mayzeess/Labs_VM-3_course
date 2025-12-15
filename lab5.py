import numpy as np
import matplotlib.pyplot as plt
import math

x_vals = np.array([0.259, 0.841, 1.562, 2.304, 2.856])
y_vals = np.array([0.018, -1.259, -1.748, -0.532, 0.911])

def lagrange_formula(x_vals, y_vals):
    n = len(x_vals)
    terms = []

    for k in range(n):
        denom = 1
        factors = []

        for j in range(n):
            if j != k:
                denom *= (x_vals[k] - x_vals[j])
                factors.append(f"(x - {x_vals[j]})")

        coeff = y_vals[k] / denom
        coeff_str = f"{coeff:.3f}"

        term = coeff_str + " * " + " * ".join(factors)
        terms.append(term)

    return " + ".join(terms)

formula_L = lagrange_formula(x_vals, y_vals)
print("\nИнтерполяционный полином Лагранжа:\n")
print(formula_L)

def lagrange_value(x, x_vals, y_vals):
    total = 0
    n = len(x_vals)
    for k in range(n):
        Lk = 1
        for j in range(n):
            if j != k:
                Lk *= (x - x_vals[j]) / (x_vals[k] - x_vals[j])
        total += y_vals[k] * Lk

    return total

def newton_table_difference(x_vals, y_vals):
    n = len(x_vals)
    coef = y_vals.copy().astype(float)
    for j in range(1, n):
        coef[j:n] = (coef[j:n] - coef[j-1:n-1]) / (x_vals[j:n] - x_vals[0:n-j])
    return coef

coef = newton_table_difference(x_vals, y_vals)

def newton_formula(x_vals, coef):
    n = len(coef)
    terms = [f"{coef[0]:.3f}"]
    for i in range(1, n):
        factor = ""
        for j in range(i):
            factor += f" * (x - {x_vals[j]})"
        terms.append(f"{coef[i]:.3f}{factor}")
    return " + ".join(terms)

formula_N = newton_formula(x_vals, coef)
print("\nИнтерполяционный полином Ньютона:\n")
print(formula_N)

def newton_value(x, x_vals, coef):
    n = len(coef)
    result = coef[0]
    mult = 1.0
    for i in range(1, n):
        mult *= (x - x_vals[i-1])
        result += coef[i] * mult
    return result



def linear_spline_coeffs(x_vals, y_vals):
    n = len(x_vals)
    a_list = []
    b_list = []

    for i in range(n - 1):
        a = (y_vals[i+1] - y_vals[i]) / (x_vals[i+1] - x_vals[i])
        b = y_vals[i] - a * x_vals[i]
        a_list.append(a)
        b_list.append(b)

    return a_list, b_list


k_list, b_list = linear_spline_coeffs(x_vals, y_vals)

print("\nЛинейные сплайны:")
for i in range(len(k_list)):
    print(f"{i+1}: {k_list[i]:.3f} * x + {b_list[i]:.3f}")


def spline_value(x, x_vals, k_list, b_list):
    for i in range(len(k_list)):
        if x_vals[i] <= x <= x_vals[i+1]:
            return k_list[i] * x + b_list[i]
    return 0


eps = float(input("\nВведите точность e: "))
x0 = float(input("Введите точку x0: "))
precision = int(-math.log10(eps))

val_L = lagrange_value(x0, x_vals, y_vals)
val_N = newton_value(x0, x_vals, coef)
val_S = spline_value(x0, x_vals, k_list, b_list)

print(f"Значение полинома Лагранжа: {val_L:.{precision}f}")
print(f"Значение полинома Ньютона: {val_N:.{precision}f}")
print(f"Значение линейного сплайна: {val_S:.{precision}f}")

xx = np.linspace(min(x_vals), max(x_vals), 600)

yy_L = np.array([lagrange_value(t, x_vals, y_vals) for t in xx])
yy_N = np.array([newton_value(t, x_vals, coef) for t in xx])
yy_S = np.array([spline_value(t, x_vals, k_list, b_list) for t in xx])

plt.figure(figsize=(10, 6))
plt.plot(xx, yy_L, label="Полином Лагранжа", linewidth=2)
plt.plot(xx, yy_N, '--', label="Полином Ньютона", linewidth=2)
plt.plot(xx, yy_S, ':', label="Линейный сплайн", linewidth=2)
plt.scatter(x_vals, y_vals, color='red', zorder=5, label="Исходные точки")
plt.grid(True)
plt.legend()
plt.title("Полиномы Лагранжа, Ньютона и линейный сплайн")
plt.xlabel("x")
plt.ylabel("y")
plt.show()
