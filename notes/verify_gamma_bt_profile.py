from fractions import Fraction as F


def interval(eta):
    total = F(0)
    for k in range(1,201):
        t,w = eta,F(0)
        while k*t/(1-t)>w:
            r = t*k%1
            w = max(w,min(r/(1-t),(1-r)/(1+t)))
            t /= 2
        total += F(1,k)-1/(k+w)
    # log 4 = 4 atanh(1/3)
    low = total+4*sum(F(1,(2*i+1)*3**(2*i+1)) for i in range(12))
    return low,low+F(1,201)+F(5,3**25)


for eta,bound in [(F(1,2),1872),(F(2,3),1967)]:
    lo,hi = interval(eta)
    assert F(bound,1000)<lo<hi<F(bound+7,1000)
    print(eta,float(lo),float(hi))
