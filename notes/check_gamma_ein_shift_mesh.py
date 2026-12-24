from flint import fmpz_mat
from math import factorial,lcm,gcd
from sympy import factorint

def mesh(m):
    L=lcm(*range(1,m+1))
    rows=[]
    for i in range(1,m+1):
        co=[i**k for k in range(1,m+1)]
        t=sum((-1)**(k-1)*(L//k)*(factorial(m)//factorial(k))*co[k-1] for k in range(1,m+1))
        rows.append(co+[t])
    for k in range(1,m+1):
        rows.append([0]*(k-1)+[factorial(k)]+[0]*(m-k+1))
    g=int(fmpz_mat(rows).hnf()[m,m])
    return L,g//factorial(m)

if __name__=="__main__":
    for m in range(2,46):
        l,c=mesh(m)
        print(m,factorint(c))
