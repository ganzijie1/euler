# 两种修正合用时的权重

沿用[逐素数下降](gamma_inverse_tensor_descend_zh.md)，令 \(R=(\log d)^{1/3}\)。可以将权重改为
\[
 (1+|b|)\,d^{2d}R^{2d}e^{O_C(d)} .
\]
最大下标为 \(N+O_C(d)\)。

对 \(L<p\le d^2/R^2\)，使用前文单极点公式，改取 \(T=\lceil 8dR\rceil\)。仍有 \(q\le2T\)，且 \(j=O(d/R^3)=O(d/\log d)\)。所以权重至多 \(d^{2d}R^{2d}e^{O_C(d)}\)，调和值至多 \(e^{O_C(d)}\)。

对 \(p>d^2/R^2\) 且 \(p\le N\)，取
\[
 k=\lceil 16L^2/p\rceil,\qquad a=\lceil\sqrt{p/k}\rceil,\qquad
 v=\lfloor\sqrt{a^2-p/k}\rfloor,\qquad i_0=k(a-v),\quad j=a+v.
\]
则 \(k=O_C(R^2),\ v=O(\sqrt a)\)，故 \(d/R^2\ll_C j\le L/3,\ 3L\le i_0\le 5L\) 且
\[
 0<i_0j-p\le k(2v+1)=O_C(R^2\sqrt d)=o(j).
\]
严格不等式由 \(p\) 为素数且两个因子都大于 1 得到。在 \(i=i_0-d-1,\ldots,i_0\) 上用 \(d+1\) 阶差分作用于 \(i^d(e_{ij}-e_{i(j-1)})\)。对数和与前 \(d\) 个倒数矩消失。只有末项中的 \(i_0j\) 跨过 \(p\)，且 \(p<i_0j<p+j<2p\)，故调和值在 \(p\) 处赋值为 \(-1\)。

为避免引入更大的素数，乘上 \(p+1,\ldots,i_0j\) 中全部素数的乘积。由间隙上界，这个乘积至多为 \(\exp(O_C(R^2\sqrt d\log d))=e^{o_C(d)}\)。修正后的差分方向范数至多 \(d^d e^{O_C(d)}\)。所有下标至少为 \(c_C d^2/R^2\)，故由 Binet 核余项，调和值至多 \(R^{2d}e^{O_C(d)}\)。

前文的小素数处理照用。大素数修正只有多项式个，系数至多 \(e^{O_C(d)}\)，最终剩余的整数至多为 \((1+|b|)R^{2d}e^{O_C(d)}\)。固定的辅助方向 \(Z_*\) 范数至多 \(d^{2d}e^{O_C(d)}\)，给出所需总界。
