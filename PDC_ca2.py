# =========================
# Name: Prajwal D C <pdc@siue.edu>
# CS 456 - Analysis of Algorithms
# Coding Assignment 2 – Matrix Multiplication Problem
# =========================
#
# Implements:
# 0 - Conventional (triple nested loop)
# 1 - Divide & Conquer (8 sub-multiplications)
# 2 - Strassen (7 sub-multiplications)  
#
# Public interface (per spec):
#   [A] = PDC_ca2(X, Y, N, T, P)
#
# Letter rules for THIS instance (per instructions):
#   Semester Fall (len=4), year 2025 -> 6469 % 26 = 21 -> 'u'
#   Due date 09/21/2025 -> digit sum = 21 -> 'u' 'Same alphabet so 'U' uppercase u
#   Lecture date 09/15/2025 -> digit sum = 24 -> 'x'
#   We'll use: u1..u10 (submatrices), U1..U7 (products), x11..x22 (results).
# =========================

import random
import time
import tracemalloc
import csv

# ---------- helpers ----------

def add(A, B):     
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def subtract(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def split(M):
    n = len(M)
    mid = n // 2
    A11 = [row[:mid] for row in M[:mid]]
    A12 = [row[mid:] for row in M[:mid]]
    A21 = [row[:mid] for row in M[mid:]]
    A22 = [row[mid:] for row in M[mid:]]
    return A11, A12, A21, A22

def join(C11, C12, C21, C22):
    top = [r1 + r2 for r1, r2 in zip(C11, C12)]
    bottom = [r1 + r2 for r1, r2 in zip(C21, C22)]
    return top + bottom

def generate_matrix(n, t):
    """
    t=0 -> even only
    t=1 -> odd only
    t=2 -> mixed (≈ half even, half odd)
    """
    mat = [[0] * n for _ in range(n)]
    if t == 0:
        for i in range(n):
            for j in range(n):
                mat[i][j] = random.randrange(0, 100, 2)
    elif t == 1:
        for i in range(n):
            for j in range(n):
                mat[i][j] = random.randrange(1, 100, 2)
    else:
        total = n * n
        ev = total // 2
        od = total - ev
        flat = [random.randrange(0, 100, 2) for _ in range(ev)] + \
               [random.randrange(1, 100, 2) for _ in range(od)]
        random.shuffle(flat)
        for i in range(n):
            for j in range(n):
                mat[i][j] = flat[i * n + j]
    return mat

# ---------- algorithms ----------

def conventional(A, B):
    "Classic triple-nested-loop multiplication."
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            Bk = B[k]
            for j in range(n):
                Ci[j] += aik * Bk[j]
    return C

def divide_and_conquer(A, B):
    "8 recursive multiplies on (n/2)x(n/2) blocks + O(n^2) additions."
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    M1 = divide_and_conquer(A11, B11)
    M2 = divide_and_conquer(A12, B21)
    C11 = add(M1, M2)

    M3 = divide_and_conquer(A11, B12)
    M4 = divide_and_conquer(A12, B22)
    C12 = add(M3, M4)

    M5 = divide_and_conquer(A21, B11)
    M6 = divide_and_conquer(A22, B21)
    C21 = add(M5, M6)

    M7 = divide_and_conquer(A21, B12)
    M8 = divide_and_conquer(A22, B22)
    C22 = add(M7, M8)

    return join(C11, C12, C21, C22)

# Letters fixed for this assignment instance
SUB_LETTER  = 'u'   # submatrices (semester/year rule)
PROD_LETTER = 'u'   # products    (due date rule)
RES_LETTER  = 'x'   # results     (lecture date rule)

def strassen(A, B):
    "Pure Strassen: 7 recursive multiplies + O(n^2) adds; recurse to 1x1."
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    # 10 submatrices: u1..u10
    u1  = subtract(B12, B22)
    u2  = add(A11, A12)
    u3  = add(A21, A22)
    u4  = subtract(B21, B11)
    u5  = add(A11, A22)
    u6  = add(B11, B22)
    u7  = subtract(A12, A22)
    u8  = add(B21, B22)
    u9  = subtract(A11, A21)
    u10 = add(B11, B12)

    # 7 products: U1..U7
    U1 = strassen(A11, u1)
    U2 = strassen(u2,  B22)
    U3 = strassen(u3,  B11)
    U4 = strassen(A22, u4)
    U5 = strassen(u5,  u6)
    U6 = strassen(u7,  u8)
    U7 = strassen(u9,  u10)

    # 4 result quadrants: x11..x22
    x11 = add(subtract(add(U5, U6), U2), U4)
    x12 = add(U1, U2)
    x21 = add(U3, U4)
    x22 = subtract(subtract(add(U1, U5), U3), U7)

    return join(x11, x12, x21, x22)

# ---------- Main Function ----------

def PDC_ca2(X, Y, N, T, P):
    """
    [A] = PDC_ca2(X, Y, N, T, P)
      X,Y : N x N matrices, or None to auto-generate based on T
      N   : matrix size
      T   : 0-even, 1-odd, 2-mixed
      P   : 0-conventional, 1-divide&conquer, 2-strassen
    """
    if X is None:
        X = generate_matrix(N, T)
    if Y is None:
        Y = generate_matrix(N, T)

    if P == 0:
        print("Using Conventional Approach")
        return conventional(X, Y)
    elif P == 1:
        print("Using Divide & Conquer Approach")
        return divide_and_conquer(X, Y)
    elif P == 2:
        print(f"Using Strassen’s Approach "
              f"(subs='{SUB_LETTER}', prods='{PROD_LETTER}', result='{RES_LETTER}')")
        return strassen(X, Y)
    else:
        raise ValueError("P must be 0 (conventional), 1 (divide&conquer), or 2 (Strassen).")

# ---------- algorithms ----------

def conventional(A, B):
    "Classic triple-nested-loop multiplication."
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k in range(n):
            aik = Ai[k]
            Bk = B[k]
            for j in range(n):
                Ci[j] += aik * Bk[j]
    return C

def divide_and_conquer(A, B):
    "8 recursive multiplies on (n/2)x(n/2) blocks + O(n^2) additions."
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    M1 = divide_and_conquer(A11, B11)
    M2 = divide_and_conquer(A12, B21)
    C11 = add(M1, M2)

    M3 = divide_and_conquer(A11, B12)
    M4 = divide_and_conquer(A12, B22)
    C12 = add(M3, M4)

    M5 = divide_and_conquer(A21, B11)
    M6 = divide_and_conquer(A22, B21)
    C21 = add(M5, M6)

    M7 = divide_and_conquer(A21, B12)
    M8 = divide_and_conquer(A22, B22)
    C22 = add(M7, M8)

    return join(C11, C12, C21, C22)

# Letters fixed for this assignment instance
SUB_LETTER  = 'u'   # submatrices (semester/year rule)
PROD_LETTER = 'u'   # products    (due date rule)
RES_LETTER  = 'x'   # results     (lecture date rule)

def strassen(A, B):
    "Pure Strassen: 7 recursive multiplies + O(n^2) adds; recurse to 1x1."
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    # 10 submatrices: u1..u10
    u1  = subtract(B12, B22)
    u2  = add(A11, A12)
    u3  = add(A21, A22)
    u4  = subtract(B21, B11)
    u5  = add(A11, A22)
    u6  = add(B11, B22)
    u7  = subtract(A12, A22)
    u8  = add(B21, B22)
    u9  = subtract(A11, A21)
    u10 = add(B11, B12)

    # 7 products: U1..U7
    U1 = strassen(A11, u1)
    U2 = strassen(u2,  B22)
    U3 = strassen(u3,  B11)
    U4 = strassen(A22, u4)
    U5 = strassen(u5,  u6)
    U6 = strassen(u7,  u8)
    U7 = strassen(u9,  u10)

    # 4 result quadrants: x11..x22
    x11 = add(subtract(add(U5, U6), U2), U4)
    x12 = add(U1, U2)
    x21 = add(U3, U4)
    x22 = subtract(subtract(add(U1, U5), U3), U7)

    return join(x11, x12, x21, x22)

# ---------- Main Function ----------

def PDC_ca2(X, Y, N, T, P):
    """
    [A] = PDC_ca2(X, Y, N, T, P)
      X,Y : N x N matrices, or None to auto-generate based on T
      N   : matrix size
      T   : 0-even, 1-odd, 2-mixed
      P   : 0-conventional, 1-divide&conquer, 2-strassen
    """
    if X is None:
        X = generate_matrix(N, T)
    if Y is None:
        Y = generate_matrix(N, T)

    if P == 0:
        print("Using Conventional Approach")
        return conventional(X, Y)
    elif P == 1:
        print("Using Divide & Conquer Approach")
        return divide_and_conquer(X, Y)
    elif P == 2:
        print(f"Using Strassen’s Approach "
              f"(subs='{SUB_LETTER}', prods='{PROD_LETTER}', result='{RES_LETTER}')")
        return strassen(X, Y)
    else:
        raise ValueError("P must be 0 (conventional), 1 (divide&conquer), or 2 (Strassen).")

# ---------- Optional helpers for your report ----------

def print_matrix(M, name):
    print(f">> {name}")
    for row in M:
        print(">>", *row)

def demo_small():
    A = [[1,2,3],[4,5,6],[7,8,9]]
    B = [[1,2,3],[4,5,6],[7,8,9]]
    print('>> "Using Strassen’s Approach"')
    print()
    print_matrix(A, "Matrix A")
    print()
    print_matrix(B, "Matrix B")
    print()
    R = PDC_ca2(A, B, 3, 2, 2)
    print_matrix(R, "Matrix R")

# ---------- Optional experiments (useful for graphs) ----------

def run_experiments(max_power=8, trials_per_case=3, csv_path="mm_experiments.csv"):
    """
    Runs (N, T, P) grid and writes min runtime + space_kib per case.
    """
    print("=== Running Experiments ===")
    header = ["N", "T", "P", "min_time_sec", "space_kib"]  # space_kib = peak traced memory
    with open(csv_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for exp in range(1, max_power + 1):
            N = 2 ** exp
            for T in (0, 1, 2):
                mats = [(generate_matrix(N, T), generate_matrix(N, T)) for _ in range(trials_per_case)]
                for P in (0, 1, 2):
                    times, spaces = [], []
                    for (X, Y) in mats:
                        tracemalloc.start()
                        t0 = time.perf_counter()
                        _ = PDC_ca2(X, Y, N, T, P)
                        t1 = time.perf_counter()
                        _, peak = tracemalloc.get_traced_memory()
                        tracemalloc.stop()
                        times.append(t1 - t0)
                        spaces.append(peak / 1024.0)  # KiB
                    row = [N, T, P, min(times), max(spaces)]
                    w.writerow(row)
                    print(f"N={N:4d}, T={T}, P={P} -> time={row[3]:.6f}s, space={row[4]:.1f} KiB")
    print(f"Saved CSV: {csv_path}")

# ---------- main ----------

if __name__ == "__main__":
    run_experiments(max_power=8, trials_per_case=3)