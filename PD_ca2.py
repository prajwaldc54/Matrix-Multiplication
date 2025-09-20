# =========================
# Name: Prajwal D C <pdc@siue.edu>
# CS 456 - Analysis of Algorithms
# Coding Assignment 2 – Matrix Multiplication Problem
# =========================
#
# This program implements three different matrix multiplication algorithms:
# 1. Conventional (triple nested loop)
# 2. Divide and Conquer
# 3. Strassen's algorithm


# 0) Imports and global settings
import random, time, tracemalloc

def add(A,B) :
    n = len(A)
    C = [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]
    return C

def subtract(A, B):
    n = len(A)
    C = [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]
    return C

def split(M):
    """Split given matrix M into four submatrices (quadrants)"""
    n = len(M)
    mid = n // 2
    A11 = [row[:mid] for row in M[:mid]]
    A12 = [row[mid:] for row in M[:mid]]
    A21 = [row[:mid] for row in M[mid:]]
    A22 = [row[mid:] for row in M[mid:]]
    return A11, A12, A21, A22

# 2) Strassen naming utilities (letters from semester/year & dates)

# 3) Algorithms
#    3a) conventional_multiply(X, Y)
#    3b) dac_multiply(X, Y)              # divide & conquer (8 mults)
#    3c) strassen_multiply(X, Y, letters)# Strassen (7 mults)

# 4) Public entry point (required): FL_ca2(X, Y, N, T, P)
#    - generate X,Y if None using T
#    - choose method by P (0/1/2)
#    - (optionally) print “Using … approach” + small matrices if N small
#    - return A

# 5) Optional experiment driver (only runs when file executed directly)
#    - loops over N ∈ {2,4,8,…}, T ∈ {0,1,2}, P ∈ {0,1,2}
#    - capture time + peak memory and save/print
if __name__ == "__main__":
    pass
