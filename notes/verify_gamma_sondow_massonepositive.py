from math import comb,ceil,lcm
from fractions import Fraction as Q
from flint import arb,ctx,fmpz_poly
from verify_gamma_sondow_massone import run


def check(h):
    F,W=run(h,shift=h)
    k=h*h
    M=len(W)-1-h+k
    assert all(w==0 for w in W[:h])
    assert all(i<=M+h for i,j in F)
    B=1+int(sum(abs(w) for w in W))
    c=[Q(1)]
    for i in range(1,k):
        c.append(-sum(c[i-j]/(j+1) for j in range(1,i+1)))
    c.append(Q(1))
    # Homogenize in t,v by using the new variable z=v/t.
    den=lcm(*(v.denominator for v in W))
    poly=fmpz_poly([int(v*den) for v in reversed(W[h:])])
    z=fmpz_poly([0,1])
    w=poly(1+z)
    cd=lcm(*(v.denominator for v in c))
    series=fmpz_poly([int(x*cd) for x in c])
    def reverse(p):
        return fmpz_poly([p[j] for j in range(k,-1,-1)])
    homogeneous=reverse(reverse(series)(1+z))
    target=w*homogeneous+den*cd*(2*B*z**k*(1+z)**(M-k)-(1+z)**M)
    assert all(target[j]==0 for j in range(h))
    A=sum(Q(1,j) for j in range(1,h+1))
    for j in range(h,M+1):
        val=ceil(Q(int(target[j]),den*cd))+8*M*M
        A-=Q(val,j*comb(M+h,j))
    assert lcm(*range(1,M+h+2))%A.denominator==0
    ctx.prec=4*M+128
    I=arb.const_euler()-arb(A.numerator)/A.denominator
    bound=Q(4*B,k*comb(k+h,k))+Q(16*M*M*(M-h+1),h*comb(M+h,h))
    assert I>0 and I<arb(bound.numerator)/bound.denominator
    print(h,M+h,I.str(8),float(bound),A.denominator.bit_length(),flush=True)


if __name__=='__main__':
    for h in (4,6,8,12,16,24):
        check(h)
