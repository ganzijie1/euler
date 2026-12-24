# 延后首个非零下标

在[端点集中构造](gamma_forest_optimal_zh.md)中固定 \(\epsilon>0\)。设 \(\delta S\) 在两个固定正常数之间。除了保持 \(M\le(1+2\epsilon)X\)，还可以让全部非零权重的下标至少为
\[
 R=\left\lfloor c\sqrt{T\log T/\log\log T}\right\rfloor,\qquad T=M/4,
\]
其中 \(c>0\) 是充分小的固定常数。这里 \(r=A_*-A\asymp_\epsilon\delta\)，故 \(rT\to\infty,\ rT\ll\sqrt{\log T}\)。

初始树以 \(R\) 为根，令 \(L_0\) 为不超过 \(T/(R+1)\) 的最大二次幂。这次 \(L_0<R\)。仍取 \(J=\lceil d_R r\rceil\)，则 \(J=o(T)\)，且 \(rR^2\to\infty\)，初始树除根外的贡献小于 \(r/2\)。

## 补上第一段分母

在 \([2R,3R]\) 内，将不整除 \(D=\operatorname{lcm}(1,\ldots,L_0)\) 的整数标记出来。每个被标记者有一个大于 \(L_0\) 且至多 \(3R\) 的素数幂因子。按二倍区间分组，Chebyshev 素数幂计数上界给出
\[
 \#\{\text{标记者}\}\le
 3R\sum_{L_0<p^a\le3R}p^{-a}
 \ll R\frac{1+\log(3R/L_0)}{\log L_0}
 \ll R\frac{\log\log T}{\log T}.
\]
最后的隐常数可对 \(0<c\le1\) 一致取值，起始尺度可依赖 \(c\)。因此存在长度至少 \(c_1\log T/\log\log T\) 的未标记连续段。

取 \(L_1\in[8R,16R)\) 为二次幂，\(q\) 为不超过 \(T/(3R+1)\) 的最大二次幂。选 \(w=\lceil L_1/q\rceil\ll R^2/T+1\)。取 \(c\) 充分小，未标记段长度至少为 \(w+1\)。取前 \(w\) 个为根，每根 \(n\) 和 \(n+1\) 都整除 \(D\)，且二者互素，故前缀已覆盖 \(4n(n+1)\)。于是新根及后代均有增长倍数 \(m_n\le 5n\)。在伸缩 \(q\) 的一层覆盖 \(L_1\) 个连续下标。其余量代价至多 \(O(w/R^2)=O(1/T)\)，因为这些新增根不需要初始树的 \(J\) 预留。

从 \(L_1\) 开始使用[平均选根](gamma_forest_prime_zh.md)，所有新增根都大于 \(R\)，且 \(L_1^2>10T\)。总新增代价仍为 \(O(1/T)=o(r)\)。从而可照旧完成精确取整。
