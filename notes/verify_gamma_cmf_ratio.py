from sympy import Matrix,eye,zeros,Rational as Q
from math import factorial as f,comb,prod
from random import Random
rng=Random(77)
def poly(A):
    w=[1]
    for a in A:
        w=[a*b+c for b,c in zip(w+[0],[0]+w)]
    return w
def uv(A,B):
    return poly([-x for x in B]),[(-1)**len(A)*x for x in poly([1+x for x in A])]
def step(A,B,i,upper):
    U,V=uv(A,B)
    r=len(B)
    D=eye(r)[1:,:].col_join(Matrix([[-a-b for a,b in zip(U,V)]]))
    if upper:
        C=D+(A[i]+1)*eye(r)
        A[i]+=1
    else:
        C=B[i]*eye(r)-D
        B[i]+=1
    return C.inv()
def quotient(U,x):
    a=b=0
    q=[]
    dq=[]
    for t in U[:0:-1]:
        b=b*(-x)-a
        a=t-a*x
        q.append(a)
        dq.append(b)
    return Matrix([q[::-1]]),Matrix([dq[::-1]])
def check(A,B):
    r=len(B)
    p=Matrix([[comb(r-3,i) for i in range(r-2)]+[(-1)**(r-1),0]])
    q=Matrix([[comb(r-2,i) for i in range(r-1)]+[(-1)**(r-1)]])
    u,v=[0]*(r-1),[0]*r
    steps=[(i,t) for t,C in enumerate((B,A)) for i,c in enumerate(C) for _ in range(c)]
    rng.shuffle(steps)
    H=eye(r)
    for i,t in steps:
        H=H*step(u,v,i,t)
    U,V=uv(A,B)
    W=Y=zeros(1,r)
    for x in range(-min(B),sorted(A)[1]+1):
        C=[a-x for a in A]+[b+x for b in B]
        L,L1=quotient(U,x)
        R,R1=quotient(V,x+1)
        L=L+R.row_join(zeros(1,1))
        L1=L1+R1.row_join(zeros(1,1))
        if min(C)<0:
            j=-min(C)
            Y=Y+L*Q((-1)**(j-1)*f(j-1),prod(f(t) for t in C if t>=0))
        else:
            w=Q(1,prod(f(t) for t in C))
            W=W+w*L
            g=sum((1 if i>=r-1 else -1)*sum(Q(1,j) for j in range(1,t+1)) for i,t in enumerate(C))
            Y=Y+w*(g*L-L1)
    assert q*H==(-1)**(r-1)*W and p*H==(-1)**(r-1)*Y,(A,B)
for r in range(3,8):
    for i in range(12):
        A=[rng.randrange(5) for _ in range(r-1)]
        B=[1,1]+[rng.randrange(1,5) for _ in range(r-2)]
        check(A,B)
print('60 exact row pairs, ranks 3 to 7')
