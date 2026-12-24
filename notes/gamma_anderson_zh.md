# Anderson 的一阶余循环与 Frobenius 方程

据 [Nakamura 关于 Galois 基本群的综述第 4–5 页](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2120-09.pdf#page=5)，令 \(H=G_{\mathbb Q(\mu_{\ell^\infty})}\)，\(W=W(\overline{\mathbb F}_\ell)\)，\(\phi\) 为 Witt Frobenius。Anderson 的 étale Gamma 在 \(T=\log(1+t)\) 的一次项含有称作 Euler–Mascheroni cocycle 的系数 \(c_\sigma\)，满足
\[
 (1-\phi)c_\sigma=\chi^{\mathrm{Soulé}}_1(\sigma)=\kappa_\ell(\sigma)
 \quad(\sigma\in H).
\]
最后一步来自此处的 Soulé 归一化。在权 1 时，构造中单位根因子的乘积为
\(\prod_{a\in(\mathbb Z/\ell^n)^\times}(1-\zeta_{\ell^n}^a)=\Phi_{\ell^n}(1)=\ell\)，所以恰给出 \(\ell\) 的 Kummer 特征。它在 \(H\) 上非零，否则 \(\ell\) 的全部 \(\ell\) 次幂根均在阿贝尔分圆扩张中。对 \(\ell^n>2\)，正实根生成的数域由 Eisenstein 判据知次数为 \(\ell^n\)，且不含非实共轭，因而不可能是阿贝尔扩张的子域。

## 一次项的系数域

取 \(\theta\in W\) 满足 \((1-\phi)\theta=1\)。存在性可先在剩余域上解 \(x-x^\ell=1\)，逐次除去误差的 \(\ell\) 次幂因子再提升。任意这样的解相差 \(\mathbb Z_\ell\)，因为 Frobenius 不动环为 \(\mathbb Z_\ell\)。因此
\[
 c_\sigma=\theta\kappa_\ell(\sigma)+b_\sigma,\quad b_\sigma\in\mathbb Z_\ell .
\]
这里只对每个元素使用方程，没有假定 \(b_\sigma\) 已延拓为有理数域上的 Galois 类。若 \(\kappa_\ell(\sigma)\ne0\)，则 \(c_\sigma\) 在 \(\mathbb Q_\ell\) 上超越。事实上 \(\phi^r(c_\sigma)=c_\sigma-r\kappa_\ell(\sigma)\) 取无穷多个不同值，若代数则只能落在同一非零多项式的有限根集中。

模 \(\ell^m\) 时，若 \(\kappa_\ell(\sigma)\) 的赋值为 \(a<m\)，则 \(\phi\) 轨道恰有 \(\ell^{m-a}\) 项。因此承载该系数剩余类的有限非分歧扩张的最小次数恰为 \(\ell^{m-a}\)。特别地，不能在一个固定有限系数扩张内通过逐层提高精度得到这一类的非零平移。这并未排除用二维有理向量空间把 \(\phi\) 表示为 Jordan 块的做法。

## 共同的一阶公式

对复端有
\[
 G(s)=\log\Gamma(1+s),\quad
 G(s)-\frac1\ell G(\ell s)
 =\sum_{k\ge2}\frac{(-1)^k\zeta(k)}k(1-\ell^{k-1})s^k.
\]
局部端的操作却是 \(G_\sigma(T)-\ell^{-1}\phi(G_\sigma)(\ell T)\)，一次项为 \(\kappa_\ell(\sigma)T\)。若在实端引入尺度变化，把 \(G(\ell s)\) 换成 \(G(\ell s)-\ell s\log\ell\)，则一次项为 \(s\log\ell\)。但相同的等式对 \(G(s)+bs\) 依然成立，任意 \(b\) 均可。因此仅仅匹配一次差分不固定实端常数。

若要求直接在数值域中有固定有理数的自同构把 \(\gamma\) 送到 \(\gamma+\log\ell\)，并固定 \(\log\ell\)，那么无穷次迭代已经蕴含 \(\gamma\) 在不动域上超越。需要独立论证这样一个作用确实尊重实周期的所有代数关系。目前从所引公式得到的是 Witt 环中的作用。
