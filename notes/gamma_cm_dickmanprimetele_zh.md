# 二倍尺度连乘与欧拉常数的指数

记 \(P_X(s)=Z_X(1+s)/\zeta(1+s)\)，沿用[自对偶截断](gamma_cm_dickmanprimechannel_zh.md)。对所有实数 \(s\ge0\)，
\[
 B_X(s)=\prod_{j\ge1}P_X(s/2^j)
 =\prod_{p\le X}\frac{1-1/p}{1-p^{-1-s}}\exp(O(X^{-1/2})).
\]
事实上各局部相对修正均非负，且对 \(v=s/2^j\) 至多
\(2p^{-d_p-1}(p^{-v}-p^{-2v})\)。括号对 j 求和至多为 1。于是
\(0\le\log B_X-\sum_{p\le X}\log((1-1/p)/(1-p^{-1-s}))\ll X^{-1/2}\)。
剩余乘积逐素数望远镜消去。

特别地，按 Mertens 乘积公式，
\[
 \lim_{X\to\infty}\frac{\log X}{\zeta(2)}B_X(1)=e^{-\gamma}.
\]
对固定 \(w\ge0\)，另一种缩放给出
\[
 \lim_{X\to\infty} B_X(w/\log X)=\exp(-\operatorname{Ein}(w)).
\]
后一式可直接对数展开，用 \((e^{-wv/\log X}-1)/v\) 替换前文的 \(h_s(v)\)，同样用连续项与误差项分开计算。

## 有限层

取 \(s=1\)，截到 \(j=J\) 的连乘是代数数，位于
\(\mathbb Q(p^{1/2^J}:p\le X)\)。忽略相对误差 \(O(X^{-1/2})\) 后，缺失的尾乘积对数绝对值至多
\[
 2^{-J}\sum_{p\le X}\frac{\log p}{p-1}=O(2^{-J}\log X).
\]
因此取 \(2^J/ \log X\to\infty\) 仍得到同一归一化极限。代数数的次数与所用素数集合都在增长。次数和高度的有限层结论尚不能传给极限。
