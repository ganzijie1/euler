# 两端同时取点时的算术下界反例

[整数权重](gamma_cm_kubertinteger_zh.md)提出的下界必须利用节点的特殊位置。对任意固定正整数 \(a,b\)，可构造整数幂乘积
\[
 W=\prod_{0<x<1}\Gamma(1+x)^{w_x},\qquad
 \sum w_x=0,\quad \sum xw_x=-b,\quad \sum |w_x|=O(Q),
\]
节点至多 \(4n\) 个，分母整除同一个 \(Q=\exp(\Theta(n))\)，并且
\[
 0<a-\log W=\exp(-\Theta(n^2)).
\]
这和 \(Z_n^b\) 有相同的零阶矩、一次矩、系数总量级和导子值。

## 构造

取前文的 \(Q,x_j,c_j\)，再取 \(t_i=i/Q,\ d_i=(-1)^{i-1}\binom ni\ (1\le i\le n)\)。定义
\[
 G(t)=\log\Gamma(1+t)+\log\Gamma(2-t),\quad
 H(t)=\log\Gamma(1+t)-\log\Gamma(2-t).
\]
令
\[
 \log W=-a\sum_j c_j G(x_j)+b\sum_{i=1}^n d_i H(t_i).
\]
因为 \(\sum d_i=1,\ \sum i d_i=0\)，两个矩符合要求。权重总量由 \(2a\sum |c_j|+2b(2^n-1)\) 控制。极限来自 \(G'(0)=-1,\ H(0)=0\)。

## 误差符号

对偶数 \(n\ge2\)，\(G\) 的 \(n\) 次 Taylor 系数为 \((2\zeta(n)-1)/n\)，奇数 \(n\ge3\) 为 \(-1/n\)。记 \(e_r\) 是全部 \(x_j\) 的初等对称式，\(h_l\) 是完全齐次对称式。插值误差给出
\[
 \sum_j c_j x_j^{n+l}=(-1)^n(e_{n-1}h_l-e_n h_{l-1}),\qquad h_{-1}=0.
\]
这可由 \(X^{n+l}\) 除以 \(\prod(X-x_j)\) 后取余式的一次系数得到，商为 \(\sum_{r=0}^l h_r X^{l-r}\)。因 \(h_l\le(\sum x_j)^l\) 且 \(e_n/e_{n-1}\le\max x_j\)，高次尾项的贡献为 \(O(e_{n-1}\sum x_j/n)\)。故
\[
 1+\sum c_jG(x_j)\asymp e_{n-1}/n>0
\]
对充分大 \(n\) 成立。

在 \(t_i\) 上插值到零，同理 \(H\) 的插值误差为 \(O(n!Q^{-n})\)，因为各 Taylor 系数有界且 \(\sum t_i=o(1)\)。由 \(e_{n-1}\ge Q^{1-n}\prod_{j=1}^{n-1}(4j+1)^2\) 可知这一项是 \(o(e_{n-1}/n)\)。于是得到所述严格单侧逼近。这里 \(G\) 的两个节点分别靠近 0 和 1，给出了与单端构造的明确区别。
