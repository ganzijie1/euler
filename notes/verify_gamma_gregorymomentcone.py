from search_gamma_gregoryprimitivecone import primitive,positive,Symbol,Poly
from math import comb
from fractions import Fraction as R
from sympy import factorint
from flint import ctx,arb
c=[0, 0, 0, 0, 0, -10, -1015, -42661, -987567, -14056024, -129201464, -775811796, -2939977905, -5967310790, -18921452, 33761777138, 85306090783, 83338546272, -822474930, -38358121085, 44965326426, 77316989662, -2, 1029242014, 51380285610, 2718496126, -31061554497, 6623269718, 0, -18771212380, 0, -20873411527, -77187789804, -85306090783, -45621129067, -11476306819, 0, 822474930, 221481779, 22868681, 0, -155272, 0, 1606, 107, 2, 0, 0, 0, 0]
n=len(c)
v={}
for a,x in enumerate(c,1):
    for p,k in factorint(a).items():v[p]=v.get(p,0)+x*k
assert not any(v.values())
p=Poly.from_list(c[::-1],gens=Symbol('x'))
from search_gamma_gregorymomentcone import moments,fmpz_poly
F=primitive(c)
assert F[1]<0
g=moments(F)
assert g(1)>0 and g[g.degree()]>0
assert not Poly.from_list([int(x) for x in g][::-1],gens=Symbol('y')).intervals(inf=1)
print(min(g(fmpz_poly([1,1])))>=0)
u=[(-1)**j*sum(x*comb(i,j) for i,x in enumerate(c)) for j in range(n)]
q=[]
for j in range(n):
    q.append(u[j]-sum((q[i]*R(1,j-i+1) for i in range(j)),R(0)))
S=sum(q[i]/i for i in range(1,n))
assert S.denominator==1 and u[0] and u[-1]==0
b=[sum(u[j]*comb(2*(n-2-j),n-2-j+i)*4**j for j in range(n-1)) for i in range(n-1)]
err=R(2*sum(map(abs,b))-abs(b[0]),4**(n-2)*2*n)
ctx.prec=7*n
print(u[0],int(S),(arb.const_euler()*u[0]+int(S)).str(9),float(err))


