"""UCS751 Assignment 1 - Question 1
Hand-simulation of a single-server FIFO queue (bank teller).
Run:  python3 question1.py
"""

# ---- Data given in the assignment -------------------------------------
interarrival = [None, 3, 2, 5, 1, 4, 6, 2]   # customer 1 arrives at t = 0
service      = [4, 5, 3, 2, 6, 3, 4, 3]
n = len(service)

# ---- Simulation (FIFO, one server) ------------------------------------
arrival, start, end, wait, in_system, idle = [], [], [], [], [], []
clock_arrival = 0
server_free_at = 0                      # time at which the server last became free
for i in range(n):
    if i > 0:
        clock_arrival += interarrival[i]
    arrival.append(clock_arrival)
    s = max(arrival[i], server_free_at)          # FIFO: start when both customer and server are ready
    start.append(s)
    idle.append(s - server_free_at)              # server idle time before this customer
    end.append(s + service[i])
    wait.append(s - arrival[i])
    in_system.append(end[i] - arrival[i])
    server_free_at = end[i]

# ---- Part (a): table ---------------------------------------------------
print("PART (a): Hand-simulation table (all times in minutes)")
print(f"{'Cust':>4} {'IAT':>4} {'Serv':>5} {'Arrive':>7} {'Start':>6} {'End':>5} "
      f"{'Wait':>5} {'InSys':>6} {'Idle':>5}")
for i in range(n):
    iat = '-' if interarrival[i] is None else interarrival[i]
    print(f"{i+1:>4} {str(iat):>4} {service[i]:>5} {arrival[i]:>7} {start[i]:>6} {end[i]:>5} "
          f"{wait[i]:>5} {in_system[i]:>6} {idle[i]:>5}")
print(f"{'Total':>4} {'':>4} {sum(service):>5} {'':>7} {'':>6} {'':>5} "
      f"{sum(wait):>5} {sum(in_system):>6} {sum(idle):>5}")

# ---- Part (b): performance measures -----------------------------------
T = end[-1]                               # simulation ends when the last customer leaves
avg_wait = sum(wait) / n
p_wait = sum(1 for w in wait if w > 0) / n
avg_sys = sum(in_system) / n
busy = sum(service)
utilisation = busy / T

print("\nPART (b): Performance measures")
print(f"Total simulation time T            = {T} min")
print(f"Average waiting time in queue      = {sum(wait)}/{n} = {avg_wait:.3f} min")
print(f"P(arriving customer must wait)     = {sum(1 for w in wait if w > 0)}/{n} = {p_wait:.3f}")
print(f"Average time in system             = {sum(in_system)}/{n} = {avg_sys:.3f} min")
print(f"Server utilisation (busy/T)        = {busy}/{T} = {utilisation:.3f}")
mean_iat = arrival[-1] / (n - 1)
mean_st = busy / n
print(f"Mean inter-arrival (observed)      = {arrival[-1]}/{n-1} = {mean_iat:.3f} min")
print(f"Mean service time (observed)       = {busy}/{n} = {mean_st:.3f} min")
print(f"lambda/mu = mean service/mean IAT  = {mean_st/mean_iat:.3f}  (>1: arrivals outpace service)")

# ---- Part (c): time-weighted vs simple event-average queue length ------
# Queue length changes only at event times (arrival, start of service).
# A customer is "in queue" from arrival[i] until start[i].
events = sorted(set(arrival + start + end + [0, T]))
def queue_len(t):
    """Number waiting (not in service) just after time t."""
    return sum(1 for i in range(n) if arrival[i] <= t < start[i])

q_after = [queue_len(t) for t in events]
area = 0.0
for k in range(len(events) - 1):
    area += q_after[k] * (events[k + 1] - events[k])     # rectangle: height * duration
Lq_time = area / T
Lq_event = sum(q_after[:-1]) / (len(events) - 1)           # naive average of values at event instants
print("\nPART (c): Mean queue length")
print(f"Time-weighted area under Q(t)      = {area:.1f} customer-minutes")
print(f"Lq (time-weighted) = area/T        = {area:.1f}/{T} = {Lq_time:.3f}")
print(f"Check: sum of waits / T            = {sum(wait)}/{T} = {sum(wait)/T:.3f}  (Little's law)")
print(f"Naive event average of Q           = {Lq_event:.3f}   <-- biased, ignores how long each level lasted")
print(f"Mean number in system L = {sum(in_system)}/{T} = {sum(in_system)/T:.3f}")
