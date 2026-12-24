# 只含相邻节点的无理性判据

固定正整数 b。定义
\[
 D_d(b)=\min_{\deg P\le d,\ P\in\mathbb Z[t],\ P(0)=0}
 \sup_{n\ge1}\left|b\left(\log(1+1/n)-1/(n+1)\right)
 -P(1/n)+P(1/(n+1))\right|.
\]
令 \(j=j(b)\) 如[整系数逼近](gamma_cm_dickmanrecipinteger_zh.md)。则
\[
 D_d(b)\asymp_b
 \begin{cases}
 d^{-3},& b\gamma\notin\mathbb Z,\\
 d^{-3(j+1)},& b\gamma\in\mathbb Z .
 \end{cases}
\]
因此无理性等价于对每个固定 b 都有 \(\liminf d^3D_d(b)>0\)。

## 反向求和

设 Q 为次数至多 d、常数项为零的实多项式，记
\(\Delta Q(t)=Q(t)-Q(t/(1+t))\)。在[倒数点集](gamma_cm_dickmanrecipmarkov_zh.md) E 上有
\[
 \|Q\|_E\le C d^3\|\Delta Q\|_E .
\]
因为 \(R(t)=(1+t)^d\Delta Q(t)\) 为次数至多 \(2d\) 的多项式，且在 0 至少二阶消失。在前文导数估计所选的 \(2d+1\) 个节点上，\(t\le1/d\)，所以 \(|R|\le e\|\Delta Q\|_E\)。由插值证明中的统一系数界，对 \(n\ge d^3\) 有
\[
 |\Delta Q(1/n)|\le C(d^3/n)^2\|\Delta Q\|_E.
\]
求和这些项再加前 \(d^3\) 个点，即得不等式。它也保证整系数离散最小值能取到。

用前文光滑逼近 \(Q_d\) 令其常数项为零，记误差为 \(\epsilon_d\)，它比任意固定负幂更小。对 \(Q_d-P\) 用上述不等式得
\(e_d(b)\le\epsilon_d+Cd^3(D_d(b)+2\epsilon_d)\)，导出两种下界。

## 局部修正

对每个固定 \(k\ge0\) 都有次数至多 d 的实多项式 \(U_k\)，其首项为 \(t^k\)，在 1 处为零，满足
\[
 \|\Delta U_k\|_E\ll_k d^{-3(k+1)}.
\]
用[导数界中的构造](gamma_cm_dickmanrecipmarkov_zh.md)，令 \(m=\lfloor d/2\rfloor,\ l=\lfloor d/(3(k+3))\rfloor,\ A=ml^2\)，取
\[
 U_k=t^k B(t)V_l(mt)^{k+3}.
\]
在 \(0\le t\le1/m\) 上 \(|B'|\le m^2,\ |B|\le1\)。由 Markov 不等式及正弦倍角公式，
\(|(V_l(mt))'|\le 2A,\ |V_l(mt)|\le\min(1,(At)^{-1})\)。
逐项求导得 \(t^2|U_k'(t)|\ll_k A^{-k-1}\)，因 \(m^2\ll A\)。相邻节点之间 \(dt/t^2\) 的积分为 1，且前 m 个非零节点均为根，故得结论。

当 \(b\gamma\) 非整数，将 \(Q_d(1)\) 改为最近整数，使用有界倍数的 \(1-U_0\) 保留原点零值，差分误差为 \(O(d^{-3})\)。随后第 1、2 阶用 \(U_1,U_2\) 舍入，再从 3 阶起用 \(t^k(1-t)^{d-k}\) 舍入，按前文估计总差分损失仍为 \(O(d^{-3})\)。

当 \(b\gamma\) 是整数，先以快速衰减的误差精确匹配 1 处值和原点的前 \(j-1\) 阶系数。再从 j 阶到 \(3(j+1)-1\) 阶用对应的 \(U_k\) 舍入，其余沿用前文方法。总差分损失为 \(O_b(d^{-3(j+1)})\)。
