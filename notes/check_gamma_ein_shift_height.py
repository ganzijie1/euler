from math import factorial
from check_gamma_ein_shift_meshlocal import valuation


def check(p, limit):
    m = min(limit, p*p-1)
    # Unsigned Stirling numbers give [Z^n](-log(1-Z))^j.
    s = [[1]]
    for n in range(1, m+1):
        prev = s[-1]
        s.append([0]+[prev[j-1]+(n-1)*prev[j] for j in range(1,n)]+[1])
    fac = [factorial(j) for j in range(m+1)]
    cases = tight = highest = 0
    for k in range(1,m+1):
        v = valuation(fac[m],p)
        mod = p**(2*v+1)
        rows = [[0 if j>n else s[n][j]*fac[j]%mod for n in range(k,m+1)]
                for j in range(k,m+1)]
        leading = [1]+[0]*(m-k)
        for i,n in enumerate(range(k,m+1)):
            e = valuation(fac[n],p)
            low,idx = min((valuation(row[i],p),a) for a,row in enumerate(rows))
            if low<e:
                scale = p**(e-low)
                inv = pow(rows[idx][i]//p**low,-1,scale)
                for a,row in enumerate(rows):
                    if a==idx:
                        continue
                    z = (row[i]//p**low*inv)%scale
                    if z:
                        row[i:] = [(u-z*w)%mod for u,w in zip(row[i:],rows[idx][i:])]
                        leading[a] = (leading[a]-z*leading[idx])%mod
                rows[idx][i:] = [u*scale%mod for u in rows[idx][i:]]
                leading[idx] = leading[idx]*scale%mod
            h = ((n-k)//(p-1)+1)//2
            if h and k%p>=2*h-1:
                actual = min(valuation(x,p) for x in leading)
                assert actual>=h,(p,n,k,h,actual)
                cases += 1
                tight += actual==h
                highest = max(highest,h)
    return cases,tight,highest


if __name__=="__main__":
    for p in (2,3,5,7,11,13,17,19):
        print(p,check(p,160),flush=True)
