n= int(input())


def prime_factorization(n):
#"""
#Compute the prime factorization of a positive integer n.
#Returns:
 #   P     - set of prime factors
   # Alpha - set of (prime, exponent) pairs representing their orders
#"""
if n < 2:
    raise ValueError(f"Input must be an integer >= 2, got {n}.")

original = n
factors = {}

# Trial division
d = 2
while d * d <= n:
    while n % d == 0:
        factors[d] = factors.get(d, 0) + 1
        n //= d
    d += 1

if n > 1:  # Remaining factor is prime
    factors[n] = factors.get(n, 0) + 1

P     = set(factors.keys())
Alpha = set(factors.items())   # Each element is (p, alpha_p)

# ── Display ──────────────────────────────────────────────────────────────
print(f"\n  n  =  {original}")

# Build factorization string  p1^a1 · p2^a2 · …
terms = " · ".join(
    f"{p}^{a}" if a > 1 else str(p)
    for p, a in sorted(factors.items())
)
print(f"     =  {terms}")
print(f"\n  P      =  {{{', '.join(str(p) for p in sorted(P))}}}")
print(f"  Alpha  =  {{{', '.join(f'({p}, {a})' for p, a in sorted(Alpha))}}}")

return P, Alpha


# ── Entry point ───────────────────────────────────────────────────────────────

if **name** == “**main**”:
raw = input(”\nEnter a positive integer n >= 2: “).strip()

try:
    n = int(raw)
except ValueError:
    raise ValueError(f"'{raw}' is not a valid integer.")

P, Alpha = prime_factorization(n)
