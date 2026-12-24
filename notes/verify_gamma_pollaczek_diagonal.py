from sympy import symbols, cancel, diff, primerange
from verify_gamma_pollaczek_prime import rr


def verify():
    z, j = symbols("z j")
    K = (1+z)**2/z/(1-z)**2
    d = (j-1)*(2*j-1)
    W = 1/(z+1)
    V = 1/(z-1)
    u = -z/(j-1)-2*(4*j-3)/d+4*(3*j-2)*W/d-2*W**2/(j-1)
    v = -z/(j-1)-2/(2*j-1)+2*W/(2*j-1)
    w = (2*j+1)/j/(2*j-1)-4*W/(2*j-1)
    for g, f, t in [
        (W/K, u, (-(8*j-5)*(2*j-1)*W-j*(10*j-7)*V)/d),
        (V/K, v, (-(5*j-3)*(2*j-1)*W-2*j*(3*j-2)*V)/d),
        (1/K/z**2, w, 2*W+2*V/(2*j-1))
    ]:
        assert cancel(g-diff(f,z)-j*diff(K,z)*f/K-t) == 0
    count = hits = 0
    for p in primerange(3,1000):
        x,y = 1,-1
        for j in range(1,(p+1)//2):
            if j >= 2:
                a,b = -(8*j-5)*(2*j-1), -j*(10*j-7)
                c,d = -(5*j-3)*(2*j-1), -2*j*(3*j-2)
                h = (j-1)*(2*j-1)*pow(a*d-b*c,-1,p)
                x,y = h*(d*x-b*y)%p, h*(a*y-c*x)%p
            val = 2*(x+y*pow(2*j-1,-1,p))%p
            assert val == rr(j,2*j-2,p)
            count += 1
            hits += val == 0 and j > 1
    print(count, hits)


if __name__ == "__main__":
    verify()
