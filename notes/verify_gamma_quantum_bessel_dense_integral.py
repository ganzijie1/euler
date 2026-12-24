"""Check the prime-power pivots by directly summing the surviving harmonic terms."""
from math import comb, isqrt


def primes(n):
    sieve = bytearray([1])*(n+1)
    for i in range(2, isqrt(n)+1):
        if sieve[i]:
            sieve[i*i::i] = bytes((n-i*i)//i+1)
    return [i for i in range(2, n+1) if sieve[i]]


def check(d):
    m = d+1
    p = next(q for q in primes(32*m) if q > 16*m)
    bound = p*p-1
    qs = primes(bound)
    for q in qs:
        power = q
        while power*q <= bound:
            power *= q
        c, k = 2, (power+1)//2
        if q == 2:
            c, k = 3, power//3+1
            k += 1-k%2
        assert m < k and k*c <= bound
        pivot = 0
        for j in range(m+1):
            i = k-j
            if c*i < power:
                break
            harmonic = sum(pow(n, -1, q) for n in range(i//power+1, c*i//power+1))
            pivot += (-1)**j*comb(m, j)*pow(i, d, q)*harmonic
        assert pivot % q == pow(k, d, q) != 0
    return len(qs)


if __name__ == '__main__':
    print(sum(check(d) for d in (2, 4, 6, 8, 10, 16, 20, 32, 40)), 'prime-power checks passed')
