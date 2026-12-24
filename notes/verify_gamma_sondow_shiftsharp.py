from math import comb, gcd, lcm
from sympy import primerange


def test(n):
    h = [0]
    scale = lcm(*range(1, n+1))
    for i in range(1, n+1):
        h.append(h[-1]+scale//i)
    b = [comb(n,i)**2*(h[n-i]-h[i]) for i in range(n+1)]
    g = gcd(*b)
    b = [x//g for x in b]
    # Exclude any prime common to the endpoint and the entire middle.
    assert gcd(b[0], *b[(n+9)//10:9*n//10+1]) == 1, n
    assert gcd(*b[:3*n//7+1]) == 1, n
    assert all(b[0] % p for p in primerange(n//3+1,n+1)), n
    return sum(b[0] % p == 0 for p in primerange(2,n+1))


if __name__ == "__main__":
    print("exceptional pairs with prime <= n",sum(test(n) for n in range(10,401)))
