"""UCS751 Assignment 1 - Question 3
Inverse transform, composition and acceptance-rejection variate generation.
Run:  python3 question3.py
"""
import math
import random

U = [0.20, 0.75, 0.40, 0.85, 0.15]

# ---------- (a) Inverse transform: Exponential, mean 5 (lambda = 0.2) -------
# F(x) = 1 - exp(-lambda x)  =>  x = -ln(1 - U)/lambda
lam = 0.2
def expo(u, mean):
    return -mean * math.log(1 - u)

print("PART (a): Exponential(mean 5) via X = -5 ln(1 - U)")
for k in range(3):
    print(f"U({k+1}) = {U[k]:.2f} -> X = -5 ln({1-U[k]:.2f}) = {expo(U[k], 5):.4f} min")

# ---------- (b) Composition method --------------------------------------
# U(4) chooses the component, U(5) generates the variate from it.
print("\nPART (b): Composition (65% Uniform[2,6], 35% Exponential mean 10)")
u_select, u_value = U[3], U[4]
if u_select <= 0.65:
    x = 2 + (6 - 2) * u_value
    comp = "Uniform[2,6]:  X = 2 + 4 U(5)"
else:
    x = expo(u_value, 10)
    comp = "Exponential(mean 10):  X = -10 ln(1 - U(5))"
print(f"U(4) = {u_select} {'<=' if u_select <= 0.65 else '>'} 0.65 -> component: {comp}")
print(f"U(5) = {u_value} -> service time X = {x:.4f} min")

# ---------- (c) Acceptance-rejection: f(x) = 3x^2 on [0,1] ---------------
# f(x)/g(x) <= 3 on [0,1], max at x = 1, so tightest c = 3.
# Accept Y~U(0,1) when U <= f(Y)/(c g(Y)) = Y^2.
c = 3
print("\nPART (c): Acceptance-rejection for f(x)=3x^2, g(x)=1")
print(f"Tightest bounding constant c = max f(x)/g(x) = 3*1^2 = {c}")
print(f"Acceptance probability = 1/c = {1/c:.4f};  expected trials = c = {c};"
      f" expected uniforms per accepted variate = 2c = {2*c}")

def ar_sample(rng):
    uniforms_used = 0
    while True:
        y = rng.random(); u = rng.random()
        uniforms_used += 2
        if u <= y * y:
            return y, uniforms_used

# Show the algorithm on the given stream U (pairs (Y,U)), then verify by simulation
print("Using given U as pairs (Y,U):")
for i in range(0, len(U) - 1, 2):
    y, u = U[i], U[i + 1]
    print(f"  Y = {y:.2f}, U = {u:.2f}, Y^2 = {y*y:.4f} -> {'accept' if u <= y*y else 'reject'}")

rng = random.Random(751)
N = 100000
samples, used = zip(*(ar_sample(rng) for _ in range(N)))
print(f"Simulation check ({N} accepted variates, seed 751):")
print(f"  average uniforms used per accepted variate = {sum(used)/N:.3f} (theory 6)")
print(f"  sample mean = {sum(samples)/N:.4f} (theory E[X] = 3/4 = 0.75)")
print(f"  sample E[X^2] = {sum(s*s for s in samples)/N:.4f} (theory 3/5 = 0.6)")
