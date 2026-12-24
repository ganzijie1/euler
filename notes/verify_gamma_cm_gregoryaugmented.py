"""Short Gregory forms via a single extra coordinate."""
from flint import arb,ctx,fmpz_mat
from math import comb,gcd,isqrt
from sympy import factorint,isprime
from verify_gamma_cm_gregoryterminal import data
from sys import argv


def solve(p):
    T,D,b=data(p)
    z=[int(t*D[0]) for t in T]
    rows=[]
    for a in range(1,p):
        if isprime(a):
            continue
        c=[0]*p
        c[a-1]=1
        for l,e in factorint(a).items():
            c[l-1]=-e
        rows.append(c)
    C=fmpz_mat(rows)
    Z=C*fmpz_mat([[(-1)**j*comb(i,j) for j in range(p)] for i in range(p)])
    F=Z*fmpz_mat([[comb(2*(p-i),p-i+j)*4**i for j in range(p+1)] for i in range(p)])
    A=(Z*fmpz_mat([[t] for t in z])).tolist()
    modulus=D[0]
    digits=4**p
    M=fmpz_mat([row+[(v[0]%modulus)*digits] for row,v in zip(F.tolist(),A)]
               +[[0]*(p+1)+[modulus*digits]])
    R,U=M.lll(transform=True,delta=0.76)
    best=None
    forms=[]
    certificates={}
    transforms=U.tolist()
    column=fmpz_mat(A)
    for i,row in enumerate(R.tolist()):
        if row[-1]:
            continue
        u=fmpz_mat([transforms[i][:-1]])
        L=int((u*Z)[0,0])
        S,t=divmod(int((u*column)[0,0]),modulus)
        assert not t and L%p==0 and (S-L//p)%p==0
        assert (u*F).tolist()[0]==row[:-1]
        B=int(2*sum(map(abs,row))-abs(row[0]))
        if L or S:
            forms.append((B,L,S))
            certificates[(L,S)]=[int(t) for t in (u*C).tolist()[0]]
        if L%(p*p)==0:
            continue
        if best is None or B<best[0]:
            best=(B,L,S,i)
    if best is None:
        print(p,'no eligible row',flush=True)
        return
    B,L,S,i=best
    ctx.prec=8*p+80
    g=0
    previous=[]
    first=None
    for cost,a,b in sorted(forms):
        for c,d in previous:
            g=gcd(g,a*d-b*c)
        if g and first is None:
            first=cost/4**p
        assert g%(p*basis_index(p,T,D))==0
        if g==p*basis_index(p,T,D):
            if len(previous)==1:
                print('basis',previous[0],(a,b),flush=True)
                if '--show' in argv:
                    print(certificates[previous[0]],certificates[(a,b)],sep='\n',flush=True)
            break
        previous.append((a,b))
    print(p,B/4**p,L,S,(arb.const_euler()*L+S).str(6),first,g,cost/4**p,flush=True)


def basis_index(p,T,D):
    q=isqrt(p)+1
    extra=q if q*(q-1)+1==p and isprime(q) else 1
    return D[0]//D[1]*extra


if __name__=='__main__':
    for s in argv[1:]:
        if s.isdigit():
            solve(int(s))
