# 仅在后段尺度比较加倍差值

设 \(w\) 为任意有限支撑整数权重。若
\[
 A_{2n}-A_n=b\ne0,\qquad U\le n\le V
\]
对整段正整数成立，则
\[
 \log|\operatorname{num} b|\ge 2V\log(V/U)-O(V).
\]
这不要求第一行出现，也不要求 \(A_j-A_1\) 完全加性。

## 证明

取素数 \(p\le V/U\)，令 \(r=\lfloor V/p\rfloor-U+1\)。沿用[伸缩的偶级数](gamma_bt_binetadditive_zh.md)，\(G(n^2)=pA_{pn}-A_n\)。在 \(U\le n\le\lfloor V/p\rfloor\) 上，\(n,pn\) 同处指定区间，故
\[
 G(4n^2)-G(n^2)=(p-1)b .
\]
对 \(G(4X)-G(X)-(p-1)b\) 模这些 \(r\) 个平方节点的首一多项式取余，由高次系数赋值界得到
\[
 v_p(b)\ge 2r-\lfloor\log_p(2r)\rfloor .
\]
乘 \(\log p\) 求和。主项为 \(2V\sum_{p\le V/U}(\log p)/p\)。起点损失 \(O(U\sum_{p\le V/U}\log p)=O(V)\)。取整损失中 \(\sum_{p\le V/U}\log(2V/p)\le\sum_{1\le n\le V}\log(2V/n)=O(V)\)。即得结论。

## 任意权重高度下的分母界

令质量一、零对数和、前 \(d\) 阶倒数矩消失，支撑在 \([1,Cd^2]\)，\(d\) 为大偶数。令 \(E=\|K_w\|_*>0\)，\(Q\) 是 \(U\le j\le2V\) 上各 \(A_j\) 的公分母。则
\[
 \log Q\ge\min\left\{
 2V\log(V/U)-O(V),\
 -\log E+d\log(U/\log d)-O_C(d)\right\}.
\]
由[小圆估计](gamma_bt_binetscalegap_zh.md)，在 \(t\le u=c d/\log d\) 时
\(|K_w(t)|\le E2^{-d}(t/u)^{d+2}\)。用伸缩密度积分得到
\[
 |\gamma+\log j-A_j|\le E\left[
 2^{1-d}\frac{(d+1)!\zeta(d+2)}{(2\pi j u)^{d+2}}+
 e^{-2\pi(j-1)u}\right].
\]
并用平凡上界 \(E/j\)，对 \(j\ge U\) 得统一上界 \(E(C'\log d/U)^d\)。若其与 \(4Q\) 的乘积至少为 1，得到第二项。否则所有 \(A_{2n}-A_n\) 均在 \(\log2\) 的 \(1/(2Q)\) 邻域内，故为同一非零格点，绝对值小于 2。由第一节得第一项。

例如取 \(E\le d^{-Bd},\ U=\lceil d^\alpha\rceil,\ 0<\alpha<1,\ V=\lceil C_0d\rceil\)。只要 \(2C_0(1-\alpha)>B+\alpha\)，就有
\[
 \log Q\ge (B+\alpha)d\log d-d\log\log d-O_C(d).
\]
这给出后段公分母增长的无条件限制。它仍允许第一行保持固定。
