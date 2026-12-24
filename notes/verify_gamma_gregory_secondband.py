from flint import fmpq as Q
from sympy import primerange
from verify_gamma_gregory_bandlift import red


def verify(p):
    inv=[Q(1)]
    for k in range(1,p):
        inv.append(-sum(inv[k-i]/(i+1) for i in range(1,k+1)))
    A=[]
    for m in range(p):
        if m==0:
            h=[]
            for c in inv:
                h.append((h[-1] if h else 0)+c)
        else:
            h=[h[0]]+[h[k]-h[k-1] for k in range(1,p)]
        A.append(-sum(h[k]/k for k in range(1,p)))
    def L(b):
        x=p//(2*b+1)
        return sum(c*(A[(b+1)*i]-A[b*i]) for i,c in zip(range(x,x+3),(1,-2,1)))
    K=2*L(1)-L(2)
    tests=triples=gaps=0
    for r in primerange(433*p//1000+1,(p+1)//2):
        d=p-2*r
        if d<3:
            continue
        T=[1]
        for j in range(1,d):
            T=[(a-b*pow(j,-1,r))%r for a,b in zip(T+[0],[0]+T)]
        vals=[]
        for x in range(1,p):
            part=red(r*r*(A[x]-A[0])+Q(pow(x,2*r,4*r*r),4*r),r)
            part+=sum(T[i]*pow(x,i+2,r)*pow(i*(i+1)*(i+2),-1,r) for i in range(1,d))
            vals.append(part%r)
        b=(vals[1]-2*vals[0])*pow(2,-1,r)%r
        a=(vals[0]-b)%r
        assert all((a*x+b*x*x-v)%r==0 for x,v in enumerate(vals,1))
        assert red(r**3*K,r)==-pow(2,-1,r)%r
        tests+=len(vals)
        if d<=.06*p:
            seq=[9*A[3*i]-16*A[4*i]+7*A[5*i] for i in range(1,(p-1)//5+1)]
            for _ in range(3):
                seq=[y-x for x,y in zip(seq,seq[1:])]
            assert any(red(r*r*q,r) for q in seq)
            triples+=1
        for k in range(1,p):
            pairs=[(u*k,(r+u*k)//(u-1)) for u in range(2,14)
                   if (r+u*k)%(u-1)==0 and r+max(u*k,(r+u*k)//(u-1))<p]
            if len(pairs)<2:
                continue
            i,j=pairs[0]
            for u,v in pairs[1:]:
                assert i*j==k*(r+i+j) and u*v==k*(r+u+v)
                def D(x):
                    return A[x+r]-A[x]
                coef=i+j-u-v
                val=D(i)+D(j)-D(u)-D(v)-r*coef*K
                assert red(r*r*val,r)==coef*pow(2,-1,r)%r
                gaps+=int(coef%r!=0)
    print(p,tests,triples,gaps,flush=True)


if __name__=='__main__':
    for p in [131,251,307,491]:
        verify(p)
