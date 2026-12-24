# 调和数余项在稀疏例外集以外的分母范围

对每个 \(0<\epsilon<1\)，存在 \(0<\delta<1\)，使充分大的 \(N\) 上，除去 \([N,2N]\) 中 \(O_\epsilon(N^\delta/\log N)\) 个整数，余下所有 \(n\) 同时满足
\[
 |qR_n-p|\gg_\epsilon 1/(nq^{1+\epsilon}),\quad
 1\le q\le\exp(N^\delta),\quad p\in\mathbb Z.
\]
这里 \(R_n=H_n-\log n-\gamma\)。以下是待复核的推导。

## 两组不成比例的多项式

取 \(\eta=\epsilon/30\)，\(d\ge 4/\eta\)，\(l=\lfloor(1-\eta)d\rfloor\)。沿用[逐阶证明](gamma_harmonic_pade_gap_zh.md)的 \(D,\mu\)，用整数系数向量 \(v\in[0,H]^{d+1}\) 记录多项式 \(V_0\)。取输出
\[
 (D\mu(X^j V_0))_{0\le j<l}.
\]
令 \(s=d+1-l\)。一组相同输出的向量个数至少为
\[
 (H+1)^s\exp(-O(d^2\log d)).
\]
取 \(H=\lceil\exp(C_\eta d\log d)\rceil\) 使这个量超过 \((H+1)^{3s/4}\)。因任一 \(r\) 维仿射空间可单射投影到某 \(r\) 个坐标上，从同组向量减去其中一个，所得向量张成的空间维数超过 \(3s/4\)。乘 \(D\) 后配上多项式部分，得整系数对 \((V,U)\)，满足
\[
 V\widehat R-U=O(X^{-l-1})
\]
及系数上界 \(\exp(O_\eta(d\log d))\)，其中 \(\widehat R\) 是形式展开。

若这些对都在同一有理函数方向上，写成互素的一对 \((B,A)\) 乘多项式 \(T\)。设 \(b=\deg B\)，由大小 \(b+1\) 的 Hankel 矩阵可逆，\(B\widehat R-A\) 的首项至晚为 \(X^{-b-1}\)。所以
\[
 \deg T\le \min(d-b,b-l)\le (d-l)/2 .
\]
这只允许至多 \((s+1)/2\) 维，矛盾。取其中两对，其行列式为非零多项式，代入形式余项可见次数至多 \(d-l-1\)。

## 覆盖分母区间

记 \(t=\log_n q\)。当 \(t\le 10/\eta\) 时直接用固定次数估计。其余情形取 \(d\) 为不小于 \((1+4\eta)t\) 的第一个网格点，网格为 \(\lceil(1+\eta)^j\rceil,\ j\ge0\)。于是
\[
 (1+4\eta)t\le d\le(1+6\eta)t,\qquad d\le 2N^\delta/\log N .
\]
选足够小的 \(\delta=\delta(\epsilon)>0\)，由上一节的系数界与伯努利交错截断余项，两个多项式对都满足
\[
 |V(n)|\le n^{(1+\eta)d},\qquad
 |V(n)R_n-U(n)|\le n^{-l-1+\eta d}.
\]
确实，展开到 \(n^{-2d-1}\)，所有截断系数绝对值和与余项常数至多 \(\exp(O_\eta(d\log d))\le n^{\eta d}\)。第二个界乘 \(q\) 后至多 \(n^{t-(1-2\eta)d}<1/2\)。

若行列式在 \(n\) 处非零，至少有一对使 \(qU(n)-pV(n)\ne0\)，故
\[
 |qR_n-p|\ge\tfrac12 n^{-(1+\eta)d}\ge \tfrac12 q^{-1-\epsilon}.
\]
每个网格点至多排除 \(d-l-1\) 个整数。对网格求和即得结论。

这个证明允许随 \(N\) 改变的例外集。不能据此保证稀疏指定的 \(2^k\) 避开例外集，也不能把原余项换成含 \(k\) 的余项后再对不同 \(k\) 共用一个行列式。

