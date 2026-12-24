"""Two pointwise positive expressions. No special functions or optimizer."""
from fractions import Fraction as Q
from math import factorial

plus=([2000,753448,24652038,181410381,-84854511,-3354902778,-7673266990,-5705374330,-1361740173,-68721985,1997],
      [0,166847,9997632,170113291,1100456031,3025154835,3614704300,1772448347,297004434,9954283,0])
minus=([2000,323136,943342,-67169037,-264912757,1298831483,6452151651,7919245209,3187236210,336796640,1695226],
       [0,87009,1639358,-20419210,-423772967,-2045306545,-3793990108,-2863152817,-797368369,-57716351,0])

def check(pair,sign):
    a,b=pair
    assert sum(b)==sign*10**10 and b[0]==b[10]==0
    for direction in (-1,1):
        terms=[]
        for j in range(11):
            scale=factorial(10)//factorial(j)
            terms.append((scale*a[j],direction*scale*b[j],25+direction*(j-5)))
        K=600
        for n in range(K+1):
            assert sum((u*r+v*n)*r**n*(factorial(30)//r) for u,v,r in terms)>0
        lead=sum(u for u,v,r in terms if r==30)
        assert lead*30**K>sum((abs(u)+abs(v)*K//r+1)*r**K for u,v,r in terms if r<30)
    A=Q(0)
    harmonic=Q(0)
    for j in range(11):
        if j:
            harmonic+=Q(1,j)
        A+=a[j]+harmonic*b[j]
    return A/sum(b)

if __name__=="__main__":
    lo=check(minus,-1)
    hi=check(plus,1)
    assert Q(228,395)<lo<hi<Q(2579,4468)
    assert 395*2579-4468*228==1
    print(lo, "< gamma <",hi)
    print("Both signs certified by integer inequalities.")
