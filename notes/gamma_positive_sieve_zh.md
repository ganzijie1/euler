# 去修正差分达到阶乘下界的例外数

沿用[去修正差分](gamma_positive_difference_density_zh.md)的最简分母 \(B_n\)。对 \(0<\eta<1/2\) 及 \(\epsilon>0\)，有
\[
 \#\{2\le n\le X:\log B_n<\eta n\log n\}
 =O_{\eta,\epsilon}(X^{3\eta/2+\epsilon}).
\]
以下取 \(X/2<n\le X\)，最后作二倍区间求和。

## 排除靠近平方倍数的下标

取很小的 \(\delta>0\) 使 \(b=2\eta+3\delta<1\)，且 \(9\delta/4<\epsilon\)。在 \([\delta,b]\) 中删除总长度小于 \(\delta\) 的有限组开区间，覆盖所有 \(1/k\) 型点。余集取为有限个闭区间。只取 \(\log p/\log X\) 在余集内的素数 p，按 \(\log p/p\) 加权，总重至少 \((2\eta+\delta+o(1))\log X\)。

对每个固定 n，满足
\[
 \lfloor n/p\rfloor\equiv j\bmod p,\qquad 1\le j\le 2/\delta+4
\]
的素数权重为 \(o(\log X)\)，误差一致。事实上 \(p>\sqrt X\) 的保留区间没有这样的素数，因为 \(X/p^2=o(1)\) 且 \(n/p\to\infty\)。其余取二倍区间 \(Y<p\le2Y\)，有 \(Y^{d+\kappa}\le X\le Y^{d+1-\kappa}\)，其中整数 \(d\ge2\) 有界且 \(\kappa>0\) 一致。仿照[平方倍数估计](gamma_positive_sparse_zh.md)，取相位 \(hn/x^2\)，作 \(d-2\) 次小间距差分。所得相位导数绝对值介于 \(cY^{-1+\kappa}\) 和 \(C(\log Y)^A Y^{-\kappa}\) 之间，且单调。这里 h 和差分间距均在该文给出的对数幂范围内。故末级和为 \(O(Y^{1-\kappa})\)，逐层返回并使用该文三角核，满足 \(\{n/m^2\}\le(2/\delta+5)/Y\) 的整数 \(Y<m\le2Y\) 至多 \(O(Y/\log^2 Y)\) 个。累加即得。边界二倍区间可向外延伸，取稍小的 \(\kappa\) 即可。

## 用零剩余类限制例外数

除上述权重外，若 \(p\nmid b_{n\bmod p}\)，则 \(v_p(c_n)<0\)，从而 \(v_p(B_n)\ge n/(2p)-1\)。故若 n 为例外，
\[
 \sum_{p\mid b_{n\bmod p}}\frac{\log p}{p}\ge(\delta/2)\log X
\]
其中仍只统计保留的素数。对全部 M 个例外求和，再按二倍区间分组，有某个 \(Y\) 使至少 \(c_\delta Y/\log Y\) 个素数各有至少 \(c_\delta M\) 个例外落在零剩余类，且 \(X^\delta/2\le Y\le X^b\)。这里用到每个区间总重有界、区间数 \(O(\log X)\)，以及单个权重 \(O(\log Y/Y)\)。

由[递推的零点界](gamma_positive_difference_density_zh.md)，每个这样的 p 只有 \(O(Y^{3/4})\) 个零剩余类。若 \(M>C_\delta Y^{3/4}\)，则每个 p 整除至少 \(c'_\delta M^2/Y^{3/4}\) 对不同例外之差，而每一非零差最多有 \(O_\delta(1)\) 个该段素因子。这将要求 \(Y^{1/4}/\log Y=O_\delta(1)\)，矛盾。于是 \(M=O_\delta(X^{3b/4})\)，得证。
