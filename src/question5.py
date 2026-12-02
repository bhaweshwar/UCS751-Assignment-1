"""UCS751 Assignment 1 - Question 5
(a) Number of runs for a given precision, (c) PERT merge-event bias and
Common Random Numbers demonstrations.  Part (b) is theory (see the solutions file).
The PERT and CRN experiments are ILLUSTRATIONS with parameters chosen by me
(they are not given in the assignment).
Run:  python3 question5.py
"""
import math
import random

# ---------------- (a) Run length ----------------------------------------
n0, mean0, s, z, E = 40, 3450.0, 620.0, 1.96, 80.0
n_req = (z * s / E) ** 2
print("PART (a): Required number of runs")
print(f"Pilot: n0 = {n0}, mean = Rs {mean0:.0f}, s = Rs {s:.0f}")
print(f"Pilot half-width = z s / sqrt(n0) = {z*s/math.sqrt(n0):.2f}")
print(f"n = (z s / E)^2 = ({z} x {s:.0f} / {E:.0f})^2 = ({z*s/E:.4f})^2 = {n_req:.3f}")
n_final = math.ceil(n_req)
print(f"Round up: n = {n_final} runs in total  ({n_final - n0} more than the pilot)")
print(f"Check: half-width with n = {n_final}: {z*s/math.sqrt(n_final):.2f}")
print("Square-root law: halving E to 40 needs n =", math.ceil((z * s / 40) ** 2),
      "(about 4x)")

# ---------------- (c1) PERT merge-event bias demo ------------------------
# Two parallel paths merge at the end node. Each path = Tri(2,4,9) + Tri(3,5,10) days.
# Both paths have identical expected length, the worst case for the merge bias.
rng = random.Random(2026)
def tri(a, mode, b):
    return rng.triangular(a, b, mode)       # random.triangular(low, high, mode)

def path():
    return tri(2, 4, 9) + tri(3, 5, 10)

mean_path = (2 + 4 + 9) / 3 + (3 + 5 + 10) / 3
runs = 200000
tot = 0.0
for _ in range(runs):
    tot += max(path(), path())              # merge event: wait for the LATER path
print("\nPART (c): PERT merge-event bias (illustrative two-path network)")
print(f"Expected length of each path (PERT critical-path estimate) = {mean_path:.3f} days")
print(f"Monte Carlo mean of max(path1, path2), {runs} runs        = {tot/runs:.3f} days")
print(f"Bias of PERT (underestimate)                               = {tot/runs - mean_path:.3f} days")

# ---------------- (c2) Common Random Numbers demo --------------------------
# Daily-review (s,S) inventory model. Demand ~ U{0..10}; lead time ~ U{1..3} days.
H, SH, ORD = 1.0, 5.0, 30.0       # holding/unit/day, shortage/unit, cost per order
DAYS = 365

def simulate(s_, S_, dem_rng, lt_rng, draw_lt_every_day):
    inv, pipeline, cost = S_, [], 0.0         # pipeline: list of [arrival_day, qty]
    for day in range(DAYS):
        for o in pipeline[:]:
            if o[0] == day:
                inv += o[1]; pipeline.remove(o)
        demand = dem_rng.randint(0, 10)
        lt = lt_rng.randint(1, 3) if draw_lt_every_day else None
        if demand > inv:
            cost += SH * (demand - inv); inv = 0
        else:
            inv -= demand
        cost += H * inv
        position = inv + sum(q for _, q in pipeline)
        if position <= s_ and not pipeline:       # reorder only if nothing outstanding
            if lt is None:
                lt = lt_rng.randint(1, 3)          # lead-time draw only when ordering
            pipeline.append([day + lt + 1, S_ - position]); cost += ORD
    return cost / DAYS

def experiment(mode, reps=300):
    diffs = []
    for r in range(reps):
        if mode == "independent":
            d1, l1 = random.Random(10 * r + 1), random.Random(10 * r + 2)
            d2, l2 = random.Random(10 * r + 3), random.Random(10 * r + 4)
            a = simulate(20, 50, d1, l1, True)
            b = simulate(25, 50, d2, l2, True)
        elif mode == "crn_dedicated":      # same seeds, one stream per input, always draw
            a = simulate(20, 50, random.Random(10 * r + 1), random.Random(10 * r + 2), True)
            b = simulate(25, 50, random.Random(10 * r + 1), random.Random(10 * r + 2), True)
        else:                               # crn_shared: one stream for demand and lead time
            sh1, sh2 = random.Random(r), random.Random(r)
            a = simulate(20, 50, sh1, sh1, False)
            b = simulate(25, 50, sh2, sh2, False)
        diffs.append(a - b)
    m = sum(diffs) / len(diffs)
    v = sum((d - m) ** 2 for d in diffs) / (len(diffs) - 1)
    return m, v

print("\nPART (c): Common Random Numbers demo, policy A (s=20,S=50) vs policy B (s=25,S=50)")
print(f"{'Method':<42}{'mean(A-B)':>10}{'Var(A-B)':>10}")
for label, mode in [("Independent streams", "independent"),
                    ("CRN, dedicated synchronised streams", "crn_dedicated"),
                    ("CRN attempt, single shared stream", "crn_shared")]:
    m, v = experiment(mode)
    print(f"{label:<42}{m:>10.3f}{v:>10.3f}")
print("Note: in this small illustrative model CRN gives only a modest reduction in Var(A-B), and the")
print("shared-stream variant was not worse here because lead times are drawn rarely. These numbers are")
print("specific to this toy model; the general argument for dedicated streams is in the written solution.")
