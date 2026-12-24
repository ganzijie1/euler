from math import lcm, gcd, log
import mpmath as mp


def compute(k):
    M = 2**k
    n = 11*M
    L = lcm(*range(1,n+1))
    H = [0]
    f = [1]
    for t in range(1,n+1):
        H.append(H[-1]+L//t)
        f.append(t*f[-1])
    A = B = clipped_A = clipped_B = 0
    width = int(M/log(M))
    for h in range(n//2+1):
        d = n-2*h
        w = (f[n]//(f[h]*f[d]))**2 << ((k-2)*d)
        row_A = row_B = 0
        for j in range(d+1):
            row_B += w
            row_A += w*(k*H[d-j]+(2-k)*H[j]-H[h])
            w = w*4*(d-j)**2//(j+1)**2
        A += row_A
        B += row_B
        if abs(h-4*M) <= width:
            clipped_A += row_A
            clipped_B += row_B
    g = gcd(A,B*L)
    q = B*L//g
    if k >= 4:
        assert B & -B == 1 << n
        assert g & -g == 1 << (n+1)
        tail = A+B*H[n//2]
        v = (tail & -tail).bit_length()-1-n-k-3
        print("endpoint",k,v)
        if k >= 6:
            assert v == 3*k-7
    mp.mp.dps = 3*M+40
    r = (mp.sqrt(353)-1)/16
    rate = 14-2*r-8*r*r+22*mp.log(r)
    main = k*mp.pi/r**2*mp.sqrt(19/(r+16*r*r))*mp.exp(-rate*M)
    err = mp.mpf(A)/(B*L)-mp.euler
    clip = mp.mpf(clipped_A)/(L*clipped_B)-mp.euler
    print(k,n,float(err/main),round(log(q)/M,4),g//(g & -g),float(clip))


if __name__ == "__main__":
    for k in range(2,8):
        compute(k)
