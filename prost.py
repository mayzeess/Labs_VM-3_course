import matplotlib.pyplot as plt
import numpy as np

# Диапазон x
x = np.linspace(0, 5, 200)  # от 0 до 5, 200 точек
y = 5 ** (0.5 * x) - 3

plt.figure(figsize=(8, 5))
plt.plot(x, y, label=r"$y = 5^{0.5x} - 3$", color='blue', linewidth=2)
plt.title("Траектория движения робота")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.legend()
plt.show()
