from math import prod, factorial, log, gcd
from flint import fmpz_mat, fmpq as Q, arb,ctx
from gamma_jacobi_log import short_kernel,valuation,primerange
from check_gamma_central_log import den,weights


def check(R,lo=1.45):
    ctx.prec=50*R
    C=weights(R)[0]
    primes=list(primerange(2,3*R+2))
    nodes=range(round(lo*R),2*R+2)
    H=[Q(0)]
    for i in range(1,2*R+2):
        H.append(H[-1]+Q(1,i))
    vals=[[valuation(n,p) for p in primes] for n in range(1,3*R+2)]
    rows=[]
    main=[]
    errors=[]
    for J in range(R-1,R+1):
        d,w=weights(J)
        for n in nodes:
            rows.append([sum(b*vals[n-J+k-1][l] for k,b in enumerate(w))*(C//d) for l in range(len(primes))])
            main.append(int(C*(H[n]-Q(1,2*n))))
            errors.append(Q(C*factorial(2*J+2),2*den(J+1)*(J+1)*prod(n*n-i*i for i in range(J+1))))
    # Scale each coordinate by a dyadic upper bound for its error.
    scale=[1<<(max(0,int(log(float(x/min(errors)),2))+1)) for x in errors]
    ker=short_kernel(fmpz_mat(rows))
    if not ker:
        return
    B=fmpz_mat([[s*t for s,t in zip(w,scale)] for w in ker])
    vectors=B.lll().tolist()
    best=[]
    for v in vectors:
        w=[int(y)//s for y,s in zip(v,scale)]
        mass=sum(w)
        if mass:
            a=sum(x*y for x,y in zip(w,main))
            bound=sum(abs(x)*y for x,y in zip(w,errors))
            true=abs(C*mass*arb.const_euler()-a)
            assert true>0 and true<arb(bound)
            best.append((float(bound),float(true),mass,a))
    if best:
        bound,true,mass,a=min(best)
        print(R,len(rows),len(ker),len(best),round(log(bound),3),round(log(true),3),len(str(abs(mass))),gcd(*(sum(x) for x in ker)),flush=True)
    else:
        print(R,'no mass',flush=True)


if __name__=='__main__':
    for R in range(6,37,3):
        check(R)
