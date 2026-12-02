"""UCS751 Assignment 1 - Question 2
LCG X(n+1) = (9 X(n) + 5) mod 16, seed 3: Hull-Dobell, generation, KS test, RANDU.
Run:  python3 question2.py
"""
from math import gcd

a, c, m, seed = 9, 5, 16, 3

# ---------- (a) Hull-Dobell theorem ----------------------------------------
def prime_factors(x):
    f, d = set(), 2
    while x > 1:
        while x % d == 0:
            f.add(d); x //= d
        d += 1
    return sorted(f)

print("PART (a): Hull-Dobell conditions for a=9, c=5, m=16")
cond1 = gcd(c, m) == 1
print(f"1) gcd(c, m) = gcd({c}, {m}) = {gcd(c, m)}  -> {'satisfied' if cond1 else 'FAILED'}")
pf = prime_factors(m)
cond2 = all((a - 1) % p == 0 for p in pf)
print(f"2) prime factors of m = {pf}; a-1 = {a-1}; (a-1) mod p = {[(a-1) % p for p in pf]} "
      f"-> {'satisfied' if cond2 else 'FAILED'}")
cond3 = (m % 4 != 0) or ((a - 1) % 4 == 0)
print(f"3) 4 | m ? {m % 4 == 0};  4 | (a-1) ? {(a-1) % 4 == 0} -> {'satisfied' if cond3 else 'FAILED'}")
print("Full period predicted:", cond1 and cond2 and cond3)

# brute-force confirmation of the period
x, seen = seed, []
while x not in seen:
    seen.append(x)
    x = (a * x + c) % m
print(f"Brute-force period = {len(seen)} (m = {m}); states visited: {sorted(seen)}")

# ---------- (b) first 8 random numbers ----------------------------------
print("\nPART (b): first 8 numbers")
x = seed
X, R = [], []
print(f"{'n':>2} {'X(n-1)':>7} {'9X+5':>6} {'X(n)':>5} {'R(n)=X/16':>10}")
for n in range(1, 9):
    prev = x
    x = (a * x + c) % m
    X.append(x); R.append(round(x / m, 4))
    print(f"{n:>2} {prev:>7} {a*prev+c:>6} {x:>5} {R[-1]:>10.4f}")

# ---------- (c) Kolmogorov-Smirnov test, first five numbers ------------------
print("\nPART (c): KS test on R(1)..R(5), alpha = 0.05, D_crit = 0.565")
sample = sorted(R[:5])
N = len(sample)
print("Ranked R(i):", sample)
print(f"{'i':>2} {'R(i)':>7} {'i/N':>6} {'i/N-R(i)':>9} {'R(i)-(i-1)/N':>13}")
Dp, Dm = [], []
for i, r in enumerate(sample, start=1):
    dp, dm = i / N - r, r - (i - 1) / N
    Dp.append(dp); Dm.append(dm)
    print(f"{i:>2} {r:>7.4f} {i/N:>6.2f} {dp:>9.4f} {dm:>13.4f}")
D = max(max(Dp), max(Dm))
print(f"D+ = {max(Dp):.4f}, D- = {max(Dm):.4f}, D = max(D+, D-) = {D:.4f}")
print("Decision:", "Fail to reject H0 (D < 0.565)" if D < 0.565 else "Reject H0 (D >= 0.565)")

# ---------- (d) RANDU ------------------------------------------------------
print("\nPART (d): RANDU  X(n+1) = 65539 X(n) mod 2^31")
M31 = 2 ** 31
xs = [1]
for _ in range(2000):
    xs.append((65539 * xs[-1]) % M31)
# 65539^2 = 6*65539 - 9 (mod 2^31)  =>  X(k+2) = 6 X(k+1) - 9 X(k) (mod 2^31)
ok = all((xs[k + 2] - 6 * xs[k + 1] + 9 * xs[k]) % M31 == 0 for k in range(len(xs) - 2))
print("X(k+2) - 6 X(k+1) + 9 X(k) = 0 (mod 2^31) for all 2000 triples:", ok)
# Consecutive triples (U1,U2,U3) satisfy 9U1 - 6U2 + U3 = integer, so they lie on few planes
ints = set()
for k in range(len(xs) - 2):
    u1, u2, u3 = xs[k] / M31, xs[k + 1] / M31, xs[k + 2] / M31
    ints.add(round(9 * u1 - 6 * u2 + u3))
print("Values of the integer 9U1 - 6U2 + U3 observed:", sorted(ints),
      f"-> only {len(ints)} parallel planes")
