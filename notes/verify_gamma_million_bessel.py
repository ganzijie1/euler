"""Bessel certificate using integer arithmetic and truncated binary splitting."""
from flint import fmpz
from verify_gamma_million import certify
import sys
from time import perf_counter


def trim(x):
    s=max(0,x.bit_length()-prec)
    return (x>>s)<<s if s else x


def block(i,j,k):
    # product ratios and prefix sums as dual numbers with epsilon^2=0
    if j-i<=12:
        q,h,r,s,t=1,1,0,0,0
        for v in range(i,j):
            w=v**3
            h,r=(h*v)<<k,(r*v+h)<<k
            q,s,t=q*w,s*w+h,t*w+r
        return tuple(map(fmpz,(q,h,r,s,t)))
    m=(i+j)//2
    q,h,r,s,t=block(i,m,k)
    Q,H,R,S,T=block(m,j,k)
    # Combine common factors of powers of two before rounding.
    out=q*Q,h*H,h*R+r*H,s*Q+h*S,t*Q+h*T+r*S
    if j-i<32768:
        return out
    out=tuple(map(trim,out))
    shift=min(max(0,x.bit_length()-prec) for x in out)
    return tuple(x>>shift for x in out) if shift else out


def logpart(i,j):
    if j-i==1:
        return fmpz(2*i+1),fmpz(1)
    m=(i+j)//2
    a,b=logpart(i,m)
    c,d=logpart(m,j)
    return a*c,b*c*pow(fmpz(9),j-m)+a*d


def source(bits):
    global prec
    prec=bits+160
    assert 4096<bits
    # a_n >= 2^(7n/4) from n/2,n/4,n/8. K_0(2n)<2^(-11n/4).
    # Keep the same parameter as earlier certificates up to the previous limit.
    k=next((k for k in range(5,25) if 4*(1<<k)>bits+200),24)
    n=1<<k
    # log(n!) <= n log(n) - n + 1 + log(n) and e > 163/60 > 2^(36/25).
    assert 163**25 > 60**25 * 2**36
    assert (144*n)//25 - 2*k - 4 > bits+200
    t0=perf_counter()
    q,h,r,s,t=block(1,4*n+1,2*k)
    print('Bessel terms',4*n,'seconds',round(perf_counter()-t0,2),flush=True)
    # mantissa truncation in positive expressions costs at most 2^-prec+1 per operation
    scale=fmpz(1)<<(bits+64)
    ratio=t*scale//(s+q)
    tail=(r*scale)//(s+q)+(h*scale//(s+q))*100+1000
    assert tail<2000 and t<100*(s+q)
    M=(bits+160)//3+1
    a,b=logpart(0,M)
    log2=(b*2*scale)//(3*a*pow(fmpz(9),M-1))
    print('logarithm terms',M,'seconds',round(perf_counter()-t0,2),flush=True)
    z=ratio-k*log2
    lo=(z-4096)>>64
    hi=(z+4096)>>64
    assert lo==hi
    return lo


if __name__=='__main__':
    certify(int(sys.argv[1]) if len(sys.argv)>1 else 1000000,source)
