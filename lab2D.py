import decimal
from decimal import Decimal, ROUND_HALF_UP, ROUND_CEILING
import math

def rounded(a):
    k = 0
    while a > 0 and a < 1:
        a *= 10
        k += 1
    return k

def main():
    xs = [
        [2.958, 0.147, 0.354, 0.238, -0.651],
        [0.127, 2.395, 0.256, 0.273, -0.898],
        [0.403, 0.184, 3.815, 0.416, -0.595],
        [0.259, 0.361, 0.281, 3.736, -0.389],
    ]

    decimal.getcontext().prec = 10

    eps = float(input('Enter epsilon: '))
    rd = rounded(eps)
    rs = [[0] * 4 for _ in range(1000)]
    deltas = [[0] * 4 for _ in range(1000)]
    newX = [0] * 4
    max_val = 0
    iteration = 0
    max_pos = 0

    for i in range(4):
        deli = -1 * xs[i][i]
        for j in range(5):
            rounded_val = Decimal(xs[i][j] / deli).quantize(Decimal(f'1.{"0" * (rd+1)}'), rounding=ROUND_HALF_UP)
            xs[i][j] = float(rounded_val)

    for i in range(1000):
        iteration += 1
        if i == 0:
            for j in range(4):
                rs[i][j] = xs[j][4]
                if abs(rs[i][j]) > max_val:
                    max_val = abs(rs[i][j])
                    for k in range(4):
                        if k == j:
                            deltas[i][k] = rs[i][j]
                            max_pos = k
                        else:
                            deltas[i][k] = 0
        else:
            for j in range(4):
                if j != max_pos:
                    tt = rs[i - 1][j] + xs[j][max_pos] * deltas[i - 1][max_pos]
                    rs[i][j] = float(Decimal(tt).quantize(Decimal(f'1.{"0" * (rd+1)}'), rounding=ROUND_HALF_UP))
            for j in range(4):
                if abs(rs[i][j]) > max_val:
                    max_val = abs(rs[i][j])
                    for k in range(4):
                        if k == j:
                            deltas[i][k] = rs[i][j]
                            max_pos = k
                        else:
                            deltas[i][k] = 0

        max_val = 0
        check = 0
        for j in range(4):
            if abs(rs[i][j]) <= eps:
                check += 1

        if check == 4:
            break

    for i in range(4):
        for j in range(iteration):
            newX[i] += deltas[j][i]

    print("num of iterations:", iteration)
    print("deltaX(1-4)          R(1-4)")
    for i in range(iteration):
        for j in range(4):
            print(f"{deltas[i][j]:.10f}\t", end="")
        print("|", end="")
        for j in range(4):
            print(f"{rs[i][j]:.10f}\t", end="")
        print()

    for i in range(1, len(newX) + 1):
        rounded_val = Decimal(newX[i - 1]).quantize(Decimal(f'1.{"0" * rd}'), rounding=ROUND_CEILING)
        print(f"x[{i}] = {rounded_val}")

if __name__ == "__main__":
    main()
