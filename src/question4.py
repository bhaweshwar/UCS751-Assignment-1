"""UCS751 Assignment 1 - Question 4
(a) Petri net for mutual exclusion: tuple, incidence matrix, place invariant, reachability.
(c) Wolfram Rule 90 cellular automaton with double buffering.
Run:  python3 question4.py
"""
from collections import deque

# ------------------ (a) Petri net --------------------------------------
P = ["A_nc", "A_cs", "B_nc", "B_cs", "mutex"]           # places
T = ["tA_enter", "tA_exit", "tB_enter", "tB_exit"]      # transitions
# Arcs: (input places) -> transition -> (output places); every weight W = 1
pre  = {"tA_enter": ["A_nc", "mutex"], "tA_exit": ["A_cs"],
        "tB_enter": ["B_nc", "mutex"], "tB_exit": ["B_cs"]}
post = {"tA_enter": ["A_cs"], "tA_exit": ["A_nc", "mutex"],
        "tB_enter": ["B_cs"], "tB_exit": ["B_nc", "mutex"]}
M0 = {"A_nc": 1, "A_cs": 0, "B_nc": 1, "B_cs": 0, "mutex": 1}

F = [(p, t) for t in T for p in pre[t]] + [(t, p) for t in T for p in post[t]]
print("PN = (P, T, F, W, M0)")
print("P  =", P)
print("T  =", T)
print("F  =", F)
print("W  = 1 for every arc")
print("M0 =", tuple(M0[p] for p in P), "(order:", P, ")")

# Incidence matrix A[p][t] = W(t,p) - W(p,t)
A = [[(1 if p in post[t] else 0) - (1 if p in pre[t] else 0) for t in T] for p in P]
print("\nIncidence matrix A (rows = places, columns = transitions):")
print(f"{'':>6}" + "".join(f"{t:>10}" for t in T))
for p, row in zip(P, A):
    print(f"{p:>6}" + "".join(f"{v:>10}" for v in row))

# Place invariant: y^T A = 0
def is_invariant(y):
    return all(sum(y[i] * A[i][j] for i in range(len(P))) == 0 for j in range(len(T)))

y = [0, 1, 0, 1, 1]         # y = (A_cs + B_cs + mutex)
print("\nCandidate invariant y =", y, "(M(A_cs)+M(B_cs)+M(mutex))")
print("y^T A = 0 ?", is_invariant(y))
const = sum(y[i] * M0[P[i]] for i in range(len(P)))
print(f"Invariant value from M0: y.M0 = {const}  =>  M(A_cs)+M(B_cs)+M(mutex) = {const} for all reachable M")
print("Other invariants:", is_invariant([1, 1, 0, 0, 0]), "(A_nc+A_cs)", is_invariant([0, 0, 1, 1, 0]), "(B_nc+B_cs)")

# Reachability (BFS) to confirm the algebraic proof
def enabled(M, t):
    return all(M[p] >= 1 for p in pre[t])
def fire(M, t):
    N = dict(M)
    for p in pre[t]:  N[p] -= 1
    for p in post[t]: N[p] += 1
    return N

start = tuple(M0[p] for p in P)
seen, queue = {start}, deque([start])
while queue:
    cur = queue.popleft()
    M = dict(zip(P, cur))
    for t in T:
        if enabled(M, t):
            nxt = tuple(fire(M, t)[p] for p in P)
            if nxt not in seen:
                seen.add(nxt); queue.append(nxt)
print("\nReachable markings (A_nc, A_cs, B_nc, B_cs, mutex):")
for s in sorted(seen, reverse=True):
    print("  ", s)
print("Any marking with A_cs = B_cs = 1 ?",
      any(s[1] == 1 and s[3] == 1 for s in seen))

# ------------------ (c) Rule 90 cellular automaton -----------------------
def rule90_step(cells):
    """Synchronous update using TWO arrays (double buffering)."""
    n = len(cells)
    new = [0] * n                                  # second buffer
    for i in range(n):
        new[i] = cells[(i - 1) % n] ^ cells[(i + 1) % n]   # periodic boundary
    return new

grid = [0, 0, 0, 0, 1, 0, 0, 0, 0]
print("\nRule 90, 9 cells, periodic boundaries")
print("t = 0 :", grid)
for t in range(1, 4):
    grid = rule90_step(grid)
    print(f"t = {t} :", grid)

# Demonstrate what goes wrong with a single array (in-place update)
bad = [0, 0, 0, 0, 1, 0, 0, 0, 0]
n = len(bad)
for i in range(n):
    bad[i] = bad[(i - 1) % n] ^ bad[(i + 1) % n]      # uses already-updated left neighbour
print("\nIn-place (single array) update of t=0 gives :", bad, " <-- wrong, not the t=1 state")
