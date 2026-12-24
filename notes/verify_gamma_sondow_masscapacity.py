from math import log
from sympy import primerange


def check(J):
    w=[1,-1]*(J//2)
    W=0
    for p in primerange(3,2*J):
        power=p
        terms=[]
        while power<2*J:
            c=-sum(1 if j%2==0 else -1 for j in range((J+power-1)//power*power,2*J,power))
            assert abs(c)<=1
            terms.append(c)
            power*=p
        W+=terms[0]
        power=p
        for a,b in zip(terms,terms[1:]+[0]):
            j=power
            while j<J:
                j*=2
            w[j-J]+=a-b
            power*=p
    assert max(map(abs,w))<=3 and sum(w)==W
    def valuation(p):
        power=p
        z=0
        while power<2*J:
            z+=sum(w[i-J] for i in range((J+power-1)//power*power,2*J,power))
            power*=p
        return z
    assert all(valuation(p)==0 for p in primerange(3,2*J))
    return W,valuation(2),W*log(J,2)/J


if __name__=="__main__":
    for k in range(2,19):
        print(k,*check(1<<k))
