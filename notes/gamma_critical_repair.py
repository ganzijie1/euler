"""Nested positive critical kernels with descending prime repair."""
from math import prod, log, isqrt, lcm
from flint import fmpq as Q
from sympy import primerange


def check(m,rounded=False,critical=False):
    assert m%20==0
    B = isqrt(4*m+1)+1
    X = [i*(i+1) for i in range((4 if critical else 2)*m+1)]
    H = [Q(0)]
    for j in range(1,X[2*m]+1):
        H.append(H[-1]+Q(1,j))
    R = [2*H[i]-H[x] for i,x in enumerate(X[:2*m+1])]
    def weights(start,end,l=0,scale=m):
        I = range(start,end+1)
        a = [Q(X[i]**(end-start-l)*(X[i]+7*scale*scale//100)**l,
               prod(X[i]-X[j] for j in I if j!=i)) for i in I]
        assert sum(a)==1
        return a
    def rule(start,end,l=0):
        return sum(w*R[i] for i,w in enumerate(weights(start,end,l),start))
    Y = rule(m,2*m,3*m//10)
    if rounded or critical:
        L = [1,1]
        for i in range(2,2*m+1):
            L.append(lcm(L[-1],int((R[i]-R[1]).q)))
        reserve = m+1+sum(L[i]//L[i-1] for i in range(2,2*m+1))
        T = 1 << (reserve.bit_length()+9*m)
        if critical:
            # Compute the finer rule without using a numerical value of gamma.
            fine = sum(a*(2*Q.harmonic(i)-Q.harmonic(i*(i+1)))
                       for i,a in enumerate(weights(2*m,4*m,6*m//10,2*m),2*m))
            gap = Y-fine
            assert gap>0
            q = 1 << (int(gap.q)*2//int(gap.p)).bit_length()
            assert 2<q*gap<=4
            target = int((q*fine).floor())+1
            D = 1 << (100*reserve).bit_length()
            T = D*q
            reserve = int(((q*Y-target+Q(1,10))*D/(Y-R[1])).ceil())
            assert 10*D<reserve<T
        raw = [(T-reserve)*a for a in weights(m,2*m,3*m//10)]
        c = [0]*m+[-(-int(x.p)//int(x.q)) for x in raw]
        assert all(0<=v-x<1 for v,x in zip(c[m:],raw))
        S = sum(c[i]*(R[i]-R[1]) for i in range(m,2*m+1))
        for i in range(2*m,1,-1):
            ratio = L[i]//L[i-1]
            unit = L[i]*(R[i]-R[1])
            assert unit.q==1 and (L[i]*S).q==1
            w = -int(L[i]*S)*pow(int(unit),-1,ratio)%ratio
            c[i] += w
            S += w*(R[i]-R[1])
        c[1] = T-sum(c)
        assert c[1]>=0 and S.q==1
        if critical:
            steps = D*target-T//2-int(S)
            assert 0<=20*steps<=c[1]
            c[1] -= 20*steps
            c[2] += 20*steps
            Z = sum(w*x for w,x in zip(c,R))/T
            assert Z==Q(target,q) and 0<q*(Z-fine)<=1
            return m,q.bit_length()-1,int(Z.q).bit_length()-1,float(q*(Z-fine))
        Z = sum(w*x for w,x in zip(c,R))/T
        assert T%int(Z.q)==0 and abs(Z-Y)<Q(1,1<<(9*m))
        return m,log(int(Z.q))/m, T.bit_length()-1
    bands = {i:prod(primerange(X[i-1]+1,X[i]+1)) for i in range(B+1,2*m+1)}
    reserve = sum(bands.values())
    T = 1 << (reserve.bit_length()+10*m)
    mass = T-reserve
    S = mass*Y
    for i in range(2*m,B,-1):
        P = bands[i]
        if P==1:
            continue
        F = rule(i//2,i)
        x,y = P*S,P*F
        w = (-int(x.p)*int(y.q)*pow(int(x.q)*int(y.p),-1,P))%P
        S += w*F
        mass += w
    assert 0<=T-mass<=reserve
    Z = (S+(T-mass)*rule(B//2,B))/T
    assert abs(Z-Y)<Q(1,1<<(10*m))
    assert all(int(Z.q)%p for p in primerange(X[B]+1,X[-1]+1))
    return m,log(int(Y.q))/m**2,log(int(Z.q))/m**2


if __name__ == '__main__':
    for m in (20,40,60,80):
        print(check(m),check(m,True),check(m,critical=True))
