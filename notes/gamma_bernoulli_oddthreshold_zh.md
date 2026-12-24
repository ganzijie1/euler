# 奇素数对数式所需整数倍的两个指数

沿用[间隔估计](gamma_bernoulli_oddgap_zh.md)，只考虑 \(100\mid m\)。定义
\[
 t_m=\min\{q\in\mathbb Z_{>0}:\|qL_m\|\le qE_m/2\},
\qquad d=\lambda-1.01\log4=1.84766037\ldots .
\]
即在 \([L_m-E_m/2,L_m+E_m/2]\) 里寻找最小的有理数分母。因为 \(E_m=e^{-dm+o(m)}\)，总有 \(t_m\le\lceil 1/E_m\rceil\)。以下是关于 \(\gamma\) 的条件分支。

* 若 \(\gamma\) 有理，最终 \(t_m=\lceil 2/(3E_m)\rceil\)，故 \(\log t_m/m\to d\)。
* 若 \(\gamma\) 无理，则 \(\liminf \log t_m/m\le d/2\)。
* 无条件有 \(\limsup \log t_m/m\ge d/2\)。更精确地，任取 \(0\le c<d/2\) 和 \(1<R<(\lambda-c)/(1.01\log4+c)\)，充分大的区间 \([M,RM]\) 中至多一个阶数满足 \(t_m\le e^{cm}\)。

第一条来自 \(D_0\) 最终被任意固定分母整除，故 \(L_m\equiv E_m\bmod1\)。区间平移到 \([E_m/2,3E_m/2]\) 后最早落入的是分子为一的分数。第三条使用间隔估计的同一行列式，其距离下界变成 \(\exp(-1.01n\log4-c(m+n)+o(m))\)。

## 第二条的证明

取 \(0<\epsilon<d/2\)，\(Q_m=\lfloor e^{(d/2+\epsilon)m}\rfloor\)。若最终总有 \(t_m>Q_m\)，将检验区间平移整数并反射，得到以 \(S_m\gamma-E_m\) 为中心、长 \(E_m\) 的区间。它完全落在两个相邻的 \(Q_m\) 阶 Farey 分数之间，允许整数平移。设两端分母 \(b\le B\)，则
\[
 B>Q_m/2,\qquad E_m<1/(bB),\qquad b<2/(Q_m E_m).
\]
取分母较小的一端 \(a_m/b_m\)，有
\[
 |b_m S_m\gamma-a_m|<1/B+b_mE_m<4/Q_m.
\]
用相邻的 \(m,n=m+100\) 做交叉相减，所得整数行列式除以共同因子 \(4^{m+k_m}\) 后绝对值小于 \(e^{-2\epsilon m+o(m)}\)。因此 \(a_m/(b_m S_m)\) 最终固定，极限为 \(\gamma\)，与无理假设矛盾。

由此只要在无穷多个阶数上证明 \(t_m\le e^{cm}\) 且固定 \(c<d\)，就能推出无理性。现有投影只给出 \(L_m\) 的各素数系数的整除性，尚未给出这样的上界。
