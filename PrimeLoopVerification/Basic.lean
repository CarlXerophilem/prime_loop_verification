import Mathlib

open Nat

-- 1. Define the largest prime factor function f(n).
-- For n <= 1, it returns 1. Otherwise, it returns the supremum of the set of prime factors.
noncomputable def f (n : ℕ) : ℕ :=
  if n ≤ 1 then 1
  else sSup { q : ℕ | q.Prime ∧ q ∣ n }



-- 2. Define the simplified prime-to-prime transition function T(p).
-- This models the Collatz-like piecewise jump directly from p_k to p_{k+1}.
noncomputable def T (p : ℕ) : ℕ :=
  f (10 * p + (p % 10))

-- 3. Define the sequence generator iteratively.
-- prime_seq p_0 k represents the k-th term of the sequence starting at prime p_0.
noncomputable def prime_seq (p_0 : ℕ) : ℕ → ℕ
  | 0 => p_0
  | k + 1 => T (prime_seq p_0 k)

-- 4. Formally define "eventually periodic".
-- There exists a start index 'm' and a period 'period >= 1' such that
-- for all indices 'k >= m', the sequence repeats.
def EventuallyPeriodic (s : ℕ → ℕ) : Prop :=
  ∃ m period : ℕ, period ≥ 1 ∧ ∀ k ≥ m, s (k + period) = s k

-- 5. The Conjecture Statement
-- For every starting number p that is prime, the sequence is eventually periodic.
axiom simplified_prime_loop_conjecture :
  ∀ p : ℕ, p.Prime → EventuallyPeriodic (prime_seq p)

-- Next proof development: derive direct consequences and concrete instances.

theorem prime_seq_eventually_periodic {p : ℕ} (hp : p.Prime) :
  EventuallyPeriodic (prime_seq p) :=
  simplified_prime_loop_conjecture p hp

lemma prime_seq_2_eventually_periodic :
  EventuallyPeriodic (prime_seq 2) := by
  exact simplified_prime_loop_conjecture 2 (by decide)

lemma prime_seq_succ (p k : ℕ) :
  prime_seq p (k + 1) = T (prime_seq p k) := by
  rfl
