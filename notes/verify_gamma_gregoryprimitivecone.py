from search_gamma_gregoryprimitivecone import primitive,positive,Symbol,Poly
from math import comb
from fractions import Fraction as R
from sympy import factorint
from flint import ctx,arb
c=[0, 0, 0, 0, 0, 0, 0, 0, 5, 865, 66729, 3064442, 94282210, 2071899047, 33831547102, 421258768061, 4069681454875, 30843692228644, 184483416762799, 871760696766556, 3239793193692010, 9353362772905416, 20445950961683380, 32030872804421459, 30982103065364480, 6610887437211964, -26731405022922360, -32063237204238601, 871210540505624, 25177399304323356, 3836729352317, -33305639029364835, -3450757149970324, 71862729372982532, 98024236923707058, 47215548596111886, 0, 4381350265997819, 13225567670475986, 3224242624730676, 0, -776186692674760, 0, 11486450562403676, 1692488199055975, -20445950962109063, 0, 20868372095106748, -28192874647138944, -86798860139377015, -71866799060854634, -19836428207706746, 0, -10531909127548417, -17389054658015791, -12037502231642598, -4565833682760618, -871210540505624, 0, 32434220162161, 0, -3836729352317, -1356766474794, -249067628022, -26994263414, -1527389706, 0, 6417227, 425683, 10526, 0, -3, 0, 0, 0, 0, 0, 0, 0, 0]
n=len(c)
v={}
for a,x in enumerate(c,1):
    for p,k in factorint(a).items():v[p]=v.get(p,0)+x*k
assert not any(v.values())
p=Poly.from_list(c[::-1],gens=Symbol('x'))
assert sum(m%2 for (l,h),m in p.intervals(sup=0) if l<0)==42
assert positive(primitive(c))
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
