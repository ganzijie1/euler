# 截断和在全部素数幂层次上的剩余项

沿用[中点公式](gamma_cm_gregorymidpoint_zh.md)，设 \(q=p^a,\ a\ge1,\ n=N-1,\ T_n(w)=\sum_{j=1}^n w^j/j\)。令
\[
 U_q=-\sum_{\zeta^q=1,\ \zeta\ne1}\zeta C(\zeta)\,T_n(1/(1-\zeta)),\quad
 h_q=\max_{1\le j\le n}\left(\left\lfloor\frac{j+q-1}{q(p-1)}\right\rfloor+v_p(j)\right).
\]
则 \(U_q\) 有理，且
\[
 v_p(S-U_q)\ge a-h_q .
\]
当 \(S\) 为整数时，特别有 \(v_p(U_q)\ge\min(0,a-h_q)\)。取 \(q=4\) 且 \(C(-1)=0\)，即得
\[
 v_2\left(2\Re\left(i C(i)T_n((1+i)/2)\right)\right)\ge\min(0,2-h_4).
\]
这只控制一个实线性组合，不能分别断定 \(C(i)\) 的实部和虚部均被同一个二次幂整除。

## 证明

令 \(X=1-z,\ y=1-X^q,\ A(z)=-\log(1-z)/z,\ g(y)=(1-1/A(y))/y\)。分解
\[
 \frac{C(X)}{A(z)}=\frac{qz C(X)}{1-X^q}-qz C(X)g(y).
\]
第一项除去极点主部后，多项式商在 \(q\mathbb Z[X]\) 中，因为分母约去 z 后是首一整系数多项式。每个极点的主部为 \(\zeta(1-\zeta)C(\zeta)/(z-(1-\zeta))\)，代入截断和的贡献即 \(U_q\)。共轭求和给出有理性。

给 \(z^j\) 赋权 \(j/(q(p-1))\)，加上系数的 p 进赋值。由于 \(y\equiv z^q\bmod p\)，y 的每项加权赋值至少 \(1/(p-1)\)。而 \(A(y)\) 的第 k 次系数赋值至少 \(-k/(p-1)\)，逆级数同样成立。因此 \(g(y)\) 的每项加权赋值至少 \(-1/(p-1)\)。乘 \(qzC(X)\) 后取第 j 项并用系数赋值为整数，得到
\[
 v_p([z^j]qzC(X)g(y))\ge a-\left\lfloor\frac{j+q-1}{q(p-1)}\right\rfloor.
\]
除以下标再求和即得所需估计。若 \(a\ge1+\lfloor\log_p n\rfloor\) 且 \(p\ge3\)，则 \(h_q\le a-1\)。因而此时 \(S\) 在 p 处整等价于 \(U_q\) 在 p 处整。对 \(p=2\) 同一条件给出 \(h_q\le a\)，也有整性等价。
