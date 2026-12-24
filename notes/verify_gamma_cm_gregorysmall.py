from flint import fmpq, fmpz_mat, fmpq_mat, arb, ctx
from math import comb
from sympy import factorint, isprime

def basis(n, full):
    rows=[]
    for a in range(1,n+1):
        if isprime(a):
            continue
        row=[0]*n
        row[a-1]=1
        for p,k in factorint(a).items():
            row[p-1]=-k
        rows.append(row)
    d=len(rows)
    Z=fmpz_mat(rows)*fmpz_mat([[(-1)**j*comb(i,j) for j in range(n)] for i in range(n)])
    A=fmpq_mat([[fmpq(1,j-i+1) if j>=i else 0 for j in range(n)] for i in range(n)])
    Q=Z*A.inv()
    U=fmpq_mat([[Q[i,j]/j for j in range(1,n)] for i in range(d)])
    S=U*fmpz_mat([[1]]*(n-1))
    B,h=(U if full else S).transpose().numer_denom()
    H=fmpz_mat(B.tolist()+[[int(i==j)*h for j in range(d)] for i in range(d)]).hnf()
    T=fmpz_mat(H.tolist()[:d]).inv().transpose()*h
    T,k=T.numer_denom()
    assert k==1
    W=fmpz_mat([[comb(2*(n-i),n-i+j)*4**i for j in range(n+1)] for i in range(n)])
    F,V=(T*Z*W).lll(transform=True)
    Y=V*T
    assert (Y*S).numer_denom()[1]==1
    return F,Y*Z,Y*S,Y*fmpz_mat(rows)

def report(n,full):
    F,Z,S,C=basis(n,full)
    ctx.prec=8*n+64
    vals=[]
    for i,row in enumerate(F.tolist()):
        b=int(2*sum(map(abs,row))-abs(row[0]))/4**n
        l=int(Z[i,0])
        s=int(S[i,0])
        vals.append((b,l,s,i))
    b,l,s,i=min(v for v in vals if v[1])
    print(n,int(full),len(vals),sum(v[0]<1 for v in vals),sum(v[0]<1 and v[1]!=0 for v in vals),
          '%.3g %.3g'%(min(vals)[0],b),l,s,(arb.const_euler()*l+s).str(5),flush=True)
if __name__=='__main__':
    for n in range(10,81,10):
        for full in [False,True]:
            report(n,full)
