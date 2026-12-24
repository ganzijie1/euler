from verify_gamma_prevost_lift import win
from math import log
from flint import fmpz_mat

def determinants(N):
 I,D,A=win(N)
 M=A.transpose()*A
 piv=M.rref()[0].tolist()
 idx=[next(i for i,b in enumerate(r) if b) for r in piv if any(r)]
 H=M.tolist()
 v=[]
 for K in (idx[:-2],idx[:-1],idx):
    B=fmpz_mat([[H[i][j] for i in K] for j in K])
    v.append(log(int(B.det()))/2)
 print(N,len(I),len(idx),round((v[0]-v[1])/N,5),round((v[0]-v[2])/N,5),round((v[1]-v[2]+log(D))/N,5),flush=True)
if __name__=='__main__':
 for N in (16,24,32,40,48,60,80,100,128):determinants(N)
