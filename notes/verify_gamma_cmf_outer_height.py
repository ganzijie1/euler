from fractions import Fraction as Q
from verify_gamma_cmf_g import reverse

def mul(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(4)]
def line(a,b):
    return [Q(a),Q(b),Q(0),Q(0)]
def inv(a,b):
    return [Q((-b)**j,a**(j+1)) for j in range(4)]

for n in range(1,81):
    x=reverse(n,5)
    N=[n,n,2*n,2*n,2*n]
    c=line(1,0)
    for m in N:
        for i in range(1,m+1):
            c=mul(c,[Q(1,i**j) for j in range(4)])
    total=c
    for j in range(1,2*n+2):
        for m in N:
            c=mul(c,line(m+1-j,-1))
        for _ in range(4):
            c=mul(c,inv(j,1))
        if j==n+1:
            assert c[0]==c[1]==0 and c[2]
        total=[a+b for a,b in zip(total,c)]
    assert not any(c)
    a,b,c,d,e=x
    t=[e+a+3*b+3*c+d,d+a+2*b+c,c+b+a,b+a]
    assert all(total[i]*t[0]==total[0]*t[i] for i in range(4))
print('80 exact four-coordinate checks')
