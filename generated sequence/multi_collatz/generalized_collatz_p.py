import time
import json
import sympy as sp
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Compressed mapping (paper's definition)
# ------------------------------------------------------------
def iterate(x, p_next, small_primes, K=1):
    x = p_next * x + K
    for p in small_primes:
        while x % p == 0:
            x //= p
    return x

def encoding_vector(x, small_primes):
    return tuple(x % p for p in small_primes)

def find_cycle(start, p_next, small_primes, K=1, max_steps=2000):
    seen = {}
    seq_x = []
    seq_vec = []
    x = start
    for i in range(max_steps):
        if x in seen:
            first = seen[x]
            cycle_x = seq_x[first:]
            cycle_vec = seq_vec[first:]
            return first, cycle_x, cycle_vec
        seen[x] = i
        seq_x.append(x)
        seq_vec.append(encoding_vector(x, small_primes))
        x = iterate(x, p_next, small_primes, K)
    return float('inf'), [], []

# ------------------------------------------------------------
# Main: first 100 primes, K=1
# ------------------------------------------------------------
start_time = time.time()

primes = list(sp.primerange(2, 1000))[:101]   # exactly 101 primes
p_next_list = primes[1:101]                   # p_{n+1} = 3,5,7,...,547

all_data = []
all_cycle_points = []

for idx in range(100):
    p_next = p_next_list[idx]
    small_primes = primes[:idx+1]

    x_start = max(3, p_next + 1)          # only x > p_{n+1}
    total_steps = 0
    count = 0
    cycles_dict = {}

    for x in range(x_start, 1001):
        pre_len, cycle_vals, cycle_vecs = find_cycle(x, p_next, small_primes, K=1)
        total_steps += pre_len
        count += 1
        if cycle_vals:
            min_idx = cycle_vals.index(min(cycle_vals))
            norm_vals = tuple(cycle_vals[min_idx:] + cycle_vals[:min_idx])
            norm_vecs = cycle_vecs[min_idx:] + cycle_vecs[:min_idx]
            if norm_vals not in cycles_dict:
                cycles_dict[norm_vals] = norm_vecs

    avg_steps = total_steps / count if count else 0

    cycle_list = []
    for vals, vecs in cycles_dict.items():
        cycle_list.append({
            "values": list(vals),
            "length": len(vals),
            "encoding_matrix": [list(v) for v in vecs]
        })
        all_cycle_points.append((p_next, len(vals)))

    all_data.append({
        "p_n+1": p_next,
        "n": idx + 1,
        "small_primes": small_primes,
        "tested_x_range": [x_start, 1000],
        "average_step_to_cycle": avg_steps,
        "cycles": cycle_list
    })

    if idx < 5:
        print(f"p_n+1 = {p_next} (n={idx+1}): avg_steps={avg_steps:.2f}")
        for c in cycle_list:
            print(f"  Cycle (len {c['length']}): {c['values']}")
            print(f"    Encoding matrix: {c['encoding_matrix']}")
        print()

overall_avg = sum(d["average_step_to_cycle"] for d in all_data) / 100
elapsed = time.time() - start_time
print(f"Overall average step-to-cycle: {overall_avg:.2f}  |  Run time: {elapsed:.2f}s\n")

# Save JSON
with open("d:/MATHs/math 3624 number theory/project/code/generalized_collatz_K1.json", "w") as f:
    json.dump({
        "description": "Generalized Collatz cycles for first 100 primes (K=1, compressed mapping)",
        "overall_average_step_to_cycle": overall_avg,
        "run_time_seconds": elapsed,
        "data": all_data
    }, f, indent=2)
print("JSON saved as 'd:/MATHs/math 3624 number theory/project/code/generalized_collatz_K1.json'")

# Scatter plot
if all_cycle_points:
    p_vals, c_lengths = zip(*all_cycle_points)
    plt.figure(figsize=(10, 5))
    plt.scatter(p_vals, c_lengths, alpha=0.6, s=30)
    plt.xlabel('p_{n+1} (prime)')
    plt.ylabel('Cycle length')
    plt.title('Cycle lengths (K=1, compressed mapping)')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()