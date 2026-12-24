# 倒数点集在零点的导数尺度

取 \(E=\{0\}\cup\{1/n:n\ge1\}\)，范数取 E 上最大绝对值。对固定正整数 j，
\[
 \sup_{\deg P\le d,\ \|P\|_E\le1}|[t^j]P|\asymp_j d^{3j}.
\]

## 上界

取 \(A=16\)，在 0 及 \(x_k=1/\lfloor A d^3/k^2\rfloor\)，\(1\le k\le d\) 插值。写 \(n_k=1/x_k,\ m_k=Ad^3/k^2\)。节点互异，因为相邻 \(m_k\) 之差至少 \(2A\)。有
\[
 \prod_{l\ne k}\frac{x_l}{|x_l-x_k|}
 =\prod_{l\ne k}\frac{n_k}{|n_k-n_l|}
 \le \frac{2(d!)^2}{(d-k)!(d+k)!}
 \exp\left(2\sum_{l\ne k}\frac1{|m_k-m_l|}\right).
\]
前面的因子由未取整时的积直接相乘得到。它至多 \(2e^{-k^2/(2d)}\)，用 \(\prod_{i=1}^k(1-(2i-1)/(d+i))\) 即得。误差指数为
\(O(k^2(1+\log d)/d^2)\)，因
\(1/|m_k-m_l|=k^2l^2/(Ad^3|k-l|(k+l))\)。
故这些乘积一致有界。插值式中第 k 个非零节点的基多项式的 j 次系数绝对值至多
\[
 C n_k(\sum_l n_l)^{j-1}/(j-1)!.
\]
零点基多项式对应上界为 \((\sum n_l)^j/j!\)。由 \(\sum n_l=O(d^3)\) 得结论。此证明还给出绝对常数 \(C_0,C_1\) 使上界为 \(C_0(C_1d^3)^j/(j-1)!\)。

## 下界

取 \(m=\lfloor d/2\rfloor\)，\(k=\lfloor d/(3j)\rfloor\)。令
\[
 B(t)=\prod_{i=1}^{m}(1-it),\qquad
 V_k(u)=\frac{1-T_k(1-2u)}{2k^2u},
\]
其中 \(T_k\) 为 Chebyshev 多项式。则 \(V_k(0)=1\)，在 \([0,1]\) 上 \(0\le V_k(u)\le\min(1,1/(k^2u))\)，由正弦倍角公式得到。多项式
\[
 t^jB(t)V_k(mt)^j
\]
次数至多 d，首个非零系数为 1，且 E 上范数至多 \((mk^2)^{-j}\)。因为前 m 个非零节点恰为根，其余点有 \(0\le mt\le1\) 且 \(0\le B(t)\le1\)。这就给出匹配下界。
