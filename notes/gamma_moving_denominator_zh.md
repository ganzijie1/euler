# 随下标变化的权重与调和数分母

取最大下标 \(X\to\infty\)，整数向量 \(w_{X,n}\) 的绝对值和记为 \(B_X\)。置
\[
 A_X=\sum_{n\le X}w_{X,n}H_{n-1},\qquad
 F_X(t)=\sum_{n\le X}w_{X,n} H_{\lfloor(n-1)/(Xt)\rfloor}\quad(0<t\le1).
\]
若 \(F_X\) 在每个 \([\delta,1]\) 上的常值区间个数 \(J_\delta\) 满足
\[
 J_\delta\big(\log(2+B_X)+\log X+\sup_{y\le X}|\vartheta(y)-y|\big)=o_\delta(X),
\]
其中 \(\vartheta(y)=\sum_{p\le y}\log p\)，则
\[
 \frac{\log\operatorname{den}(A_X)}X
 =\operatorname{meas}\{t\in(0,1]:F_X(t)\ne0\}+o(1).
\]
特别地，当 \(J_\delta=O_\delta(1)\) 且 \(\log B_X=o(X)\) 时由素数定理即可应用。

固定 \(0<\delta<1\)。当 \(p\ge\delta X\) 时，充分大的 \(X\) 有
\(p A_X\equiv F_X(p/X)\pmod p\)。每一段上的非零常数清除仅依赖 \(\delta\) 的分母后，绝对值为 \(O_\delta(B_X)\)。所以在这一段上，原本应进入分母却被约去的素数的对数和为 \(O_\delta(\log(2+B_X))\)。端点按每个 \(O(\log X)\) 计，素数对数和由 \(\vartheta\) 估计。小素数贡献至多 \(\vartheta(\delta X)+O(\sqrt X\log X)\)，送 \(\delta\) 趋于零得到公式。

## 固定次数支撑上的任意多项式组合

取[固定卷积](gamma_convolution_denominator_zh.md)中的整数序列 \(w\)，最大下标 \(M\ge2\)，令
\[
 u_k=\sum_{j=0}^k c_{k,j}w^{*j},\qquad c_{k,k}\ne0,\quad
 \log(2+\sum_j|c_{k,j}|)=o(M^k).
\]
取 \(X=M^k\)。对 \(n\ge\delta X\)，只有 \(k-j=O_\delta(1)\) 的卷积幂有贡献，且每一幂中偏离 \(M\) 的因子数有界。因此 \(J_\delta=O_\delta(1)\)。在 \(t>(M-1)/M\) 的最后一段（除去长度 \(1/X\) 的末端），只有最大下标贡献，且下标为 1 的调和数系数是 \(c_{k,k}w_M^k\)。故
\[
 \liminf_k M^{-k}\log\operatorname{den}\sum_n u_{k,n}H_{n-1}\ge1/M .
\]
这也覆盖每一步自由调整较低次幂系数的情形。
