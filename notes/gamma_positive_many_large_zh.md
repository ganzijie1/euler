# 多个独立方向上的高度下界

取[线性下标](gamma_positive_linear_zh.md)中的 \(L=K/2,\ N=8K\)，\(K\in[Ch,2Ch)\)，\(C\) 为充分大固定常数。记
\[
 D(t)=\binom{t+h-1}{h},\qquad
 \mathcal P=\{p\text{ 为素数}:N/3<p<N/2\}.
\]
沿用[实正解与整数格](gamma_positive_uniform_margin_zh.md)的矩阵 \(T\)。写组合的单项式系数为 \(c_{n-1}=D(n)z_n\)。每个整数向量 \(v=(x_s,y_s)\) 都有 \(z_n\) 为整数，且
\[
 |z_n|\le3\cdot2^h\|v\|_\infty
\]
因为 \(z_n\) 是 \(x_s+y_s-y_{s-1}\) 的 \(h\) 阶差分，越界项取零。

## 大素数对应的两个位置

若 \(Tv=0\)，对 \(p\in\mathcal P\) 必有
\[
 D(p)z_p+D(2p)z_{2p}=0.
\]
因此 \(z_p\ne0\) 迫使
\[
 \|v\|_\infty\ge\frac{D(2p)}{3\cdot2^h\gcd(D(p),D(2p))}
 \ge C^{h/2}e^{-O(h)}
\]
其中指数常数与 \(C\) 无关，起始阶数可依赖 \(C\)。

证明最后一个不等式。令 \(B\) 为 \(2p+j\) 对所有奇数 \(1\le j<h\) 的乘积，项数 \(k=\lfloor h/2\rfloor\)。对素数 \(\ell>2h\)，若同时整除某个 \(2p+j\) 与 \(p+i,\ 0\le i<h\)，则整除非零奇数 \(j-2i\)，不可能。故 \(B\) 中大于 \(2h\) 的素因子连同重数全部进入比值。因 \(2p+j\) 是奇数等差数列，对奇素数 \(\ell\le2h\)，每个 \(\ell^a\) 的倍数至多有 \(k/\ell^a+1\) 个，故小素数部分对数至多
\[
 k\sum_{\ell\le2h}\frac{\log\ell}{\ell-1}+\pi(2h)\log(2N)
 \le k\log h+O(h),
\]
求和只取素数。使用 Mertens 估计，固定 \(C\) 后充分大的 \(h\) 满足 \(\log(2N)\le2\log h\)。又 \(\log B\ge k\log(Ch)\)，即得所需界。

## 在固定投影的核中仍独立

即使限制到 \(Tv=0,\ S(v)=A(v)=0\)，所有 \(c_{p-1}\) 仍线性独立。若有关系，沿用[投影独立性证明](gamma_positive_uniform_margin_zh.md)，可得到
\[
 f(n)=a+bH_{n-1}+R(n)+\sum_{p\in\mathcal P}d_p\mathbf1_{n=p}
\]
其中 \(R=P/G,\ \deg P<h\)，\(f\) 完全加性。在 \(L\le t<K\) 的整数处，\(t,t+1,2t,2t+2\) 全部小于 \(N/3\)。同样的差分极点论证给出 \(b=0,\ R=0,\ f(2)=0,\ a=0\)。对每个 \(p\in\mathcal P\)，有 \(f(p)=f(2p)=0\)，故 \(d_p=0\)。

因此小于上述下界的整数向量所张成的空间，至少缺少 \(\#\mathcal P\sim N/(6\log N)\) 个独立方向。即使预先去掉两个目标投影，仍有同样的余维障碍。
