#!/usr/bin/env python
# solving queens problem for board of SIZE
# queens-23rec.py recursive version
# Mikhail (myke) Kolodin, 2026-03-03, 2.4.1

SIZE = 4

def psolution(sol):
    for i, c in enumerate(sol):
        print("abcdefghijklmnopqrstuvwxyz"[i] + str(c+1), end=" ")
    print()

def rc_queens(n_col, width, sol):
    global cnt
    if len(sol) == width:
        cnt += 1
        print("solution %2d: " % cnt, sol, end=", ")
        psolution(sol)
    else:
        for n_row in range(width):
            if safe_queen(n_row, n_col, sol):
                rc_queens(n_col+1, width, sol+[n_row])

def safe_queen(new_row, new_col, sol):
    for col in range(len(sol)):
        if sol[col] == new_row or abs(col - new_col) == abs(sol[col] - new_row):
            return False
    return True

def main():
    for n in range(SIZE):
        rc_queens(1, SIZE, [n])

assert SIZE > 0
cnt = 0
main()
