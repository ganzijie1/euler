# 固定倍长度时，单位上的完全可加函数

取 \(K=\lfloor b/(N+1)\rfloor\ge 10^6,\ p>K\) 为素数。设
\[
 F(n)=\sum_{j=0}^N u_j\binom nj,\qquad u_j\in\mathbb F_p
\]
在 \(1\le n\le b\) 上完全可加，即 \(F(xy)=F(x)+F(y)\) 对正整数 \(xy\le b\) 成立。则存在 \(\lambda\in\mathbb F_p\) 使
\[
 F(x)=\lambda q_p(x)\quad(p\nmid x),\qquad
 q_p(x)=(x^{p-1}-1)/p\bmod p .
\]
若 \(N<p\)，则 F 在单位上为零。事实上 \(p>20(N+1)\) 时用[互素分数插值](gamma_dwork_logisticpolylog_zh.md)的论证即可，那里要用 \(p\le b\)，若 \(p>b\) 将分数分子的上界改为 \(\lfloor b/k\rfloor\)，归纳至 \(k=N+1\) 后即有 \(F(1)=\cdots=F(N+1)=0\)。若 \(N<p\le20(N+1)\)，可用下文的短周期情形。

以下 \(N\ge p\)。设 \(m=p^s\le N<pm,\ M=pm,\ D=\lfloor N/m\rfloor\)。由 \((1+T)^m=1+T^m\bmod p\) 知 F 以 M 为周期，且对任一整数 u，\(F(u+mz)\) 是 z 的次数至多 D 的通常多项式。

## 乘子归纳

归纳证明对 \(k\le\lceil\sqrt p\rceil\)，
\[
 Q_k(x)=F(kx)-F(x)-F(k)=0\qquad(p\nmid x).
\]
当 \(k\le K\) 时，\(Q_k\) 为次数不超过 N 的二项式多项式，在 \(1,\ldots,N+1\) 上为零，故恒零。此时 \(F(k)=0\)。归纳时 \(k>K\)，对于所有 \(1\le j<k\) 有 \(Q_k(jx)=Q_k(x)\) 在单位上成立，由两次应用已知的加法公式即得。

给定模 \(A=m\) 或 M 的单位 x，可在乘以若干个小于 k 的正整数后移至正代表 \(u\le2A/k\)。事实上 \(0,x,\ldots,(k-1)x\) 的圆周间距给出 \(jx\equiv\pm w\)，其中 \(0<w\le A/k,\ 1\le j<k\)。若取负号，将 w 倍增至 \(A/k<w'\le2A/k\)，再乘 \(\lfloor A/w'\rfloor<k\)，负数的正代表便落在目标范围内。因为都是单位，余数不会为零。

若 \(2M\le b\)，用 \(A=M\) 即可，因 \(ku\le b\)。此论证也适用于前述 \(N<p,\ M=p,\ 2p\le b\) 的情形。

## 长周期时的斜率计数

设 \(2M>b\)，故 \(p>500000 D\)。用 \(A=m\) 移动任一单位类至 u。只要证明该类全部提升 \(u+mz\) 上 \(Q_k\) 恒零，就能由乘子不变性推回原类。允许把 u 再作倍增，只需仍取正代表。令
\[
 \alpha=u/m,\qquad W=10000D/k.
\]
取整点 \((j,c)\) 满足 \(1\le j<k,\ 0<j\alpha-c\le W\)。每个点给出一个根 \(z=-c/j\bmod p\)，因为
\[
 j(u+mz)\equiv ju-cm\bmod M,\qquad 0<k(ju-cm)\le10000Dm\le b .
\]
不同有理斜率对应不同的根，因叉积绝对值小于 \(kW<p\)。

若 \(W\ge4\)，共有至少 \((k-1)(W-1)\) 个点。若 \(W<4\)，将 u 倍增到 \(100D/k\le\alpha<200D/k\)，可行是因为 \(k>2500D\)。对 \(1\le c\le 50D\)，区间 \(c/\alpha<j\le(c+W)/\alpha\) 完全在 \(0<j<k\) 内，长度至少 50。因此共有至少 \(2450D\) 个点。

记不同斜率数为 B。按点为本原向量的 r 倍来计数。对固定 r，缩小后的本原点在
\(0<j<k/r,\ 0<j\alpha-c\le W/r\)
内。按斜率排序，相邻向量与原点组成的三角形内部不交，每个面积至少 \(1/2\)，所以个数至多 \(1+2kW/r^2\)。当然也至多 B。第一种情况下 \(r\le k\le kW/4\)，第二种情况下 \(1\le c<200D\)，故 \(r\le200D\)。若 \(B\le D\)，总点数至多
\[
 100 D+r_{\max}+2kW/100
\]
（按 \(r\le100\) 和 \(r>100\) 分开）。两种情形均与下界矛盾。因此根数超过 D，归纳完成。

## 生成单位群

由[比值论证](gamma_dwork_logisticpowers_zh.md)，不超过 \(\lceil\sqrt p\rceil\) 的正整数生成模 M 的单位群。故 F 在该群上是加法同态。主单位群由 \(1+p\) 生成，\(q_p(1+p)=-1\bmod p\)，而商群阶 \(p-1\) 与 p 互素。因此同态均为所述形式。
