from flint import fmpq as Q, fmpq_mat, fmpq_poly
import sys

sizes = [int(x) for x in sys.argv[1:]] or [1,2,4,8,12,16]
a = [Q(0),Q(1)]
e = [Q(1)]
for i in range(1,2*max(sizes)+2):
    e.append(sum(j*a[j]*e[i-j] for j in range(1,i+1))/i)
    a.append(sum(a[j]*e[i+1-j] for j in range(1,i+1))/i)
c = [j*v for j,v in enumerate(a)]

def pencil(x,m,k):
    def mat(j):
        return fmpq_mat([[x[i+r+j] for i in range(m+1)] for r in range(m+1)])
    return mat(k).solve(mat(k+1)).charpoly()

def above(f,t):
    return all(v>=0 for v in f(fmpq_poly([t,1])).coeffs())

def locate(f):
    left,right = Q(0), Q(4)
    assert above(f,right) and not above(f,left)
    for _ in range(52):
        mid = (left+right)/2
        if above(f,mid):
            right = mid
        else:
            left = mid
    return left,right

def near(f,lower,limit):
    result = Q(0) if lower else Q(4)
    l,r = locate(f)
    for d in range(1,limit+1):
        j = int(l*d)
        while not above(f,Q(j+1,d)):
            j += 1
        if lower:
            result = max(result,Q(j,d))
        else:
            result = min(result,Q(j+1,d))
    return result

for m in sizes:
    f,g = pencil(a,m,1),pencil(c,m,0)
    lo,hi = locate(f)[0],locate(g)[1]
    print(m,lo,hi,near(f,True,m),near(g,False,m),flush=True)

