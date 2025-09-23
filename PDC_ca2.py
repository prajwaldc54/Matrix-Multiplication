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


