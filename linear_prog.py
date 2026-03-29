#!/usr/bin/env python3
"""linear_prog - Simplex method for linear programming."""
import sys

def simplex(c, A, b):
    m = len(A)
    n = len(c)
    tableau = []
    for i in range(m):
        row = list(A[i]) + [0]*m + [b[i]]
        row[n + i] = 1
        tableau.append(row)
    obj = [-x for x in c] + [0]*m + [0]
    tableau.append(obj)
    total_vars = n + m
    basis = list(range(n, n + m))
    for _ in range(1000):
        pivot_col = None
        min_val = -1e-10
        for j in range(total_vars):
            if tableau[-1][j] < min_val:
                min_val = tableau[-1][j]
                pivot_col = j
        if pivot_col is None:
            break
        pivot_row = None
        min_ratio = float('inf')
        for i in range(m):
            if tableau[i][pivot_col] > 1e-10:
                ratio = tableau[i][-1] / tableau[i][pivot_col]
                if ratio < min_ratio:
                    min_ratio = ratio
                    pivot_row = i
        if pivot_row is None:
            return None, None
        basis[pivot_row] = pivot_col
        pivot_val = tableau[pivot_row][pivot_col]
        tableau[pivot_row] = [x / pivot_val for x in tableau[pivot_row]]
        for i in range(m + 1):
            if i != pivot_row:
                factor = tableau[i][pivot_col]
                tableau[i] = [tableau[i][j] - factor * tableau[pivot_row][j] for j in range(total_vars + 1)]
    solution = [0] * n
    for i in range(m):
        if basis[i] < n:
            solution[basis[i]] = tableau[i][-1]
    obj_val = tableau[-1][-1]
    return solution, obj_val

def test():
    c = [5, 4]
    A = [[6, 4], [1, 2], [1, 1]]
    b = [24, 6, 6]
    sol, val = simplex(c, A, b)
    assert sol is not None
    assert abs(val - 21) < 0.01
    assert abs(sol[0] - 3) < 0.01
    assert abs(sol[1] - 1.5) < 0.01
    c2 = [1, 1]
    A2 = [[1, 0], [0, 1]]
    b2 = [4, 3]
    sol2, val2 = simplex(c2, A2, b2)
    assert abs(val2 - 7) < 0.01
    c3 = [3, 2]
    A3 = [[1, 1], [2, 1]]
    b3 = [4, 6]
    sol3, val3 = simplex(c3, A3, b3)
    assert val3 is not None
    assert abs(val3 - 10) < 0.01
    print("All tests passed!")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("linear_prog: Linear programming. Use --test")
