from math import comb, lcm
from flint import fmpz_mat


def row(n):
    den = lcm(*range(1, n+1))
    h = [0]
    for i in range(1, n+1):
        h.append(h[-1]+den//i)
    a = [0]*(n+1)
    for i in range(n):
        a.append(a[-1]+2*comb(n,i)**2*(h[n-i]-h[i]))
    return a+[0]*150


def check(limit, size):
    w = [row(i) for i in range(limit+size)]
    counts = [0]*size
    for r in range(2, size+1):
        for n in range(1, limit+1):
            for j in range(n+1, 2*n+1):
                d = fmpz_mat([w[i][j:j+r] for i in range(n,n+r)]).det()
                if d <= 0:
                    print("nonpositive", n,j,r,d)
                    return
                counts[r-1] += 1
        print(r,counts[r-1])


if __name__ == "__main__":
    check(45,16)
