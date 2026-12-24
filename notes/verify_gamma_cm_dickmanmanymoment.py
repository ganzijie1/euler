from math import factorial as f,comb
Q,P=1,0
S=0
parts=[0]
for i in range(340):
    parts.append(parts[-1]+(-1)**i*f(i))
for j in range(1,170):
    S=parts[2*j]
    q=sum(comb(j,i)*f(j)//f(i) for i in range(j+1))
    p=sum(comb(j,i)*(f(j)//f(i))*parts[i] for i in range(1,j+1))
    assert (q*S-p)%f(j)**2==0
    assert p*Q-q*P==f(j-1)**2
    Q,P=q,p
print('tested 169')
