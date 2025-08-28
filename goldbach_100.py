"""
goldbach_100.py
Check Goldbach's Conjecture for even numbers up to 100 and print the prime pairs.
Usage: python goldbach_100.py
"""
import math

def sieve(n):
    is_prime = [True]*(n+1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(math.isqrt(n))+1):
        if is_prime[p]:
            for m in range(p*p, n+1, p):
                is_prime[m] = False
    return [i for i, v in enumerate(is_prime) if v]

def goldbach_pairs(n):
    primes = sieve(n)
    prime_set = set(primes)
    pairs = []
    for p in primes:
        q = n - p
        if p > q:
            break  # ensure unique pairs with p <= q
        if q in prime_set:
            pairs.append((p, q))
    return pairs

if __name__ == "__main__":
    max_n = 100
    all_ok = True
    for even in range(4, max_n+1, 2):
        pairs = goldbach_pairs(even)
        pairs_str = ", ".join(f"{p}+{q}" for p, q in pairs)
        print(f"{even}: {pairs_str}")
        if not pairs:
            all_ok = False
    print("\nResult:", "All even numbers up to 100 satisfy Goldbach's Conjecture." if all_ok else "Counterexample found.")








    