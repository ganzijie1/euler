from fractions import Fraction as F
from math import log
from sympy import primerange
from check_gamma_ein_shift_meshlocal import valuation


def local(p,C,d,N,coords=None):
    e=max(valuation(x.denominator,p) for a in C for x in a)
    mod=p**e
    def code(x):
        a=x*mod
        return int(a.numerator)*pow(a.denominator,-1,mod)%mod
    values=[[code(C[j][i]) for j in range(d)] for i in range(N+1)]
    rows=[[x for i in range(1,N+1) for x in values[max(0,i-k)]]
          for k in range(N)]
    for n in range(1,N+1):
        vs=[]
        start=(n-1)*d
        if coords is not None:
            coords.append([e-min([e]+[valuation(r[start+j],p) for r in rows[:n]]) for j in range(d)])
        for i in range(start,start+d):
            v,j,l=min((valuation(row[k],p),h,k)
                      for h,row in enumerate(rows[:n]) for k in range(i,start+d))
            if v>=e:
                vs.extend([0]*(start+d-i))
                break
            for row in rows[:n]:
                row[i],row[l]=row[l],row[i]
            scale=p**(e-v)
            vs.append(e-v)
            inv=pow(rows[j][i]//p**v,-1,scale)
            for h,row in enumerate(rows[:n]):
                if h==j:
                    continue
                z=row[i]//p**v*inv%scale
                if z:
                    row[i:]=[(a-z*b)%mod for a,b in zip(row[i:],rows[j][i:])]
            rows[j][i:]=[a*scale%mod for a in rows[j][i:]]
        assert vs==sorted(vs,reverse=True)
        yield vs[::-1]


def moments(N,d):
    g=[-F(1)]
    for i in range(1,N+1):
        g.append(-sum(g[i-j]/(j+1) for j in range(1,i+1)))
    C=[[F(0)]+[g[i]/i for i in range(1,N+1)]]
    for j in range(1,d):
        C.append([sum((C[-1][k]*C[0][i-k] for k in range(1,i)),F(0)) for i in range(N+1)])
    return C


def check(N,d):
    C=moments(N,d)
    result=[[1]*d for _ in range(N)]
    for p in primerange(N+2):
        prev=[0]*d
        for n,vs in enumerate(local(p,C,d,N),1):
            assert all(x<=y for x,y in zip(prev,vs))
            prev=vs
            for j,v in enumerate(vs):
                result[n-1][j]*=p**v
    for i in (1,2,3,4,10,N):
        print(d,i,result[i-1] if i<=4 else [round(log(a)/(i*log(i)),4) for a in result[i-1]],flush=True)


if __name__=='__main__':
    for d in (1,2,3,4):
        check(48,d)
