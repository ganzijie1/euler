# 多项式权重与端点项

设 \(x=2^\ell,\ N=4x,\ w_n=x^{3n}/(n!)^3\)。对整系数多项式 \(P,Q\) 记
\[
 S(P,Q)=\sum_{n=0}^N w_n(P(n)+H_n Q(n)).
\]
设两多项式次数至多 \(d=O(x)\)，系数最大绝对值为 \(H\ge1\)。若 \(S(P,Q)=0\) 且
\[
 \log H+d\log x < (2-\epsilon)x\log x
\]
其中 \(\epsilon>0\) 固定，则充分大的 \(x\) 上存在整系数多项式 \(U,V\)，使
\[
 Q=\mathcal D V,\quad P=\mathcal D U-t^2 V,\qquad
 \mathcal D U=t^3U(t)-x^3U(t+1),
\quad U(N+1)+H_N V(N+1)=0 .
\]
反过来，这些等式显然给出 \(S=0\)。

## 约化

从最高次往下消元可唯一写成
\[
 Q=\mathcal D V+Q_0,\qquad P=\mathcal D U-t^2 V+P_0,
\qquad \deg Q_0,\deg P_0\le2.
\]
由 \(n^3w_n=x^3w_{n-1}\)，有
\[
 S(P,Q)=S(P_0,Q_0)-x^3w_N(U(N+1)+H_N V(N+1)).
\]
余项系数至多 \(H x^d e^{O(x)}\)。把 \(t^j\) 按 \(x^j\) 计权，约化 \(t^{k+3}\) 使用 \(x^3(t+1)^k\)，其权范数至多 \(x^{k+3}(1+1/x)^k\)。含 \(H_n\) 的部分另加 \(t^{k+2}\)，放大因子每步仍为 \(O(1)\)。共至多 \(2d+2\) 步。这也给出 \(U,V\) 的整性。

若余项非零，端点项的二进赋值至少为 \(3N\ell-O(x)\)。在[单尺度六行行列式](gamma_cubic_bessel_den_zh.md)中以余项系数为最后一行，最后一行的内积也满足同一赋值下界，因此
\[
 \log H+d\log x\ge 2x\log x-O(x).
\]
矛盾。故余项恒零，由实数等式得端点条件。

## 调和平均与导数修正

设 \(P\) 为非零整系数多项式，\(S(P,0)\ne0\)，考虑
\[
 R_P=\frac{S(-P'/3,P)}{S(P,0)} .
\]
若 \(P\) 不在 \(\mathcal D\) 的像中，设 \(R_P=a/b\) 既约。对多项式对 \((-bP'-3aP,3bP)\) 作同一约化，第二个余项必非零，于是
\[
 \log\max(|a|,b)+\log H(P)+d\log x\ge 2x\log x-O(x).
\]
若 \(P=\mathcal D V\)，则直接求导并望远镜相消得到
\[
 R_P=H_N-\frac{V'(N+1)}{3V(N+1)}.
\]
此时整个比值由端点给出。

## 非负多项式不能退化为端点项

对充分大的 \(x\)，若实多项式 \(P\) 在 \(0,\ldots,4x\) 全非负且非零，次数至多 \(2x\)，则 \(P\notin\operatorname{im}\mathcal D\)。这个限制与系数高度无关。

否则令 \(W(t)=-V(t+1)\)，由望远镜公式 \(x^3 w_j W(j)=\sum_{n=0}^j w_n P(n)\) 非负且递增，\(W(N)>0\)。对 \(0\le j\le2x\)，因 \(w_j\ge1\)（先增后减且 \(w_{2x}>1\)），有 \(0\le W(j)\le w_N W(N)\)。牛顿插值遂给出
\[
 W(N)\le w_N W(N)\sum_{j=0}^{2x}2^j\binom{4x}{j}
 \le w_N W(N)2^{6x}.
\]
但 \(\log w_N=12x(1-\log4)+O(\log x)\)，且 \(12(\log4-1)>6\log2\)，矛盾。

因此对非负的整系数权重，若 \(\log H(P)+d\log x\le (2-\epsilon)x\log x\) 且比值有界或仅对数增长，则导数修正比值的约分分母至少为 \(\exp(\epsilon x\log x-O(x))\)。同样的论证也适用于直接用 \(P(n)H_n\) 作分子。

## 整值多项式不必多付一次阶乘

若 \(P\) 是次数 \(d\le2x\) 的非零整值多项式，且 \(0\le P(n)\le H\) 对 \(0\le n\le N\) 成立，则以上两个比值的既约分子分母都满足
\[
 \log\max(|a|,b)+\log H\ge (2x-d)\log x-O(x).
\]
证明时直接估计 \(d!P\) 的加权系数范数 \(\|\,\sum a_jt^j\,\|_x=\sum|a_j|x^j\)。在二项式基展开，\(|\Delta^iP(0)|\le 2^i H\)，且
\[
 \left\|d!\binom ti\right\|_x
 \le\frac{d!}{i!}\prod_{j<i}(x+j)\le (3x)^d.
\]
因此 \(\|d!P\|_x\le H x^d e^{O(x)}\)，导数的加权范数至多再乘 \(d/x\)。清分母后对整系数多项式对直接使用约化的加权界，得到所述结论。
