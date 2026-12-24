"""Prime-power translations of all twelve tensor entries."""
from functools import cache
from verify_gamma_ein_hp_tensor import cols
@cache
def tensor(n):
    x,y=cols(n,3)
    u,v=cols(n,4)
    return ([i*j for i in x for j in u],[4*i*j-3*k*l for i,k in zip(y,x) for j,l in zip(u,v)])
def check(n,m,shift,mod):
    S,T=tensor(n)
    X,Y=tensor(m)
    assert all((x-y)%mod==0 for x,y in zip(X,S))
    assert all((x-y-shift*z)%mod==0 for x,y,z in zip(Y,T,S))
count=0
for p in (2,3,5,7,11,13,17,19):
    for n in range(101):
        b,r=divmod(n,p)
        check(r,n,9*b**4+4*b**3-12*b**2,p)
        count+=1
print(count,"prime checks")
count=0
for p,k in ((7,2),(11,2),(13,2),(7,3)):
    for n in (0,1,p-1,p,p+1,2*p,3*p+1):
        z=n//p
        check(n,n+p**k,p**(k-1)*(36*z**3+12*z**2-24*z),p**k)
        count+=1
print(count,"higher-power checks")
