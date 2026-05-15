import sympy

def get_primes(limit):
    return list(sympy.primerange(0, limit))

def generalized_collatz_step(x, n_index, primes):
    """
    Implements T_n(x): 
    1. Multiply by p_{n+1} + 1
    2. Divide by all primes p_i where i <= n
    """
    p_next = primes[n_index]
    val = p_next * x + 1
    
    # Divide out all prime factors <= p_n
    for i in range(n_index):
        p = primes[i]
        while val % p == 0:
            val //= p
    return val

def detect_cycles(n_limit=100, x_max=1000):
    primes = get_primes(1000) # Get enough primes for the first 100 steps
    dynamical_system_morphisms = {}

    for n in range(1, n_limit):
        p_n_plus_1 = primes[n]
        found_loops = set()
        
        for start_x in range(1, x_max):
            trajectory = []
            curr = start_x
            
            # Using Floyd's Cycle-Finding logic or simple history
            history = {}
            step = 0
            while curr not in history and step < 500:
                history[curr] = step
                trajectory.append(curr)
                curr = generalized_collatz_step(curr, n, primes)
                step += 1
            
            if curr in history:
                loop_start_idx = history[curr]
                loop = tuple(trajectory[loop_start_idx:])
                # Sort loop to treat (17, 47, 37) and (47, 37, 17) as the same morphism
                canonical_loop = tuple(sorted(loop))
                if canonical_loop not in found_loops and len(loop) > 0:
                    found_loops.add(canonical_loop)
        
        if found_loops:
            dynamical_system_morphisms[p_n_plus_1] = list(found_loops)
            
    return dynamical_system_morphisms

# Example usage for your project:
results = detect_cycles(n_limit=10, x_max=200)
for p, loops in results.items():
    print(f"Morphisms for p_n+1={p}: {loops}")