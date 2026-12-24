# 总量为一时的矩阵上界

令 \(H_n^*=C_n-\log n+\zeta(2)P(n)/288=\gamma+G(n)\)，其中函数如[八阶核](gamma_eight_kernel_zh.md)。考虑
\[
 b_d=\min_{\deg p\le d,\ p(0)=0,\ p(1)=1}
 \sum_{n=2}^{2d}[x^n]p^2\,H_n^* .
\]
它可以只用有理数、\(\pi^2\) 与素数对数计算。事实上令 \(J_d=(H_{i+j}^*)_{1\le i,j\le d}\)，有
\[
 b_d=1/(\mathbf1^t J_d^{-1}\mathbf1),\qquad
 b_d-\gamma\asymp d^{-16}.
\]
由[正核](gamma_eight_monotone_zh.md)，目标是 \(\gamma+\int K(u)p(e^{-u})^2du\)，因此严格凸。下界来自[Markov 估计](gamma_eight_degree_zh.md)的第一步。上界取 \(p=xA_l^{6}\)，\(l=\lfloor d/14\rfloor\)，利用[平均核](gamma_eight_filter_zh.md)的界，积分在 \(u\le1\) 是 \(O(l^{-16})\)，剩余在 \(u\ge1\) 是 \(O(l^{-24})\)。

## 新素数的作用

写极小多项式 \(p_d=xr\)。对 \(x(1-x)h(x)\) 作变分，得 \(r\) 在正测度
\(x^2(1-x)K(-\log x)\,dx/x\)
下与次数至多 \(d-2\) 的多项式正交。因此 \(r\) 次数为 \(d-1\)，根均在 \((0,1)\)，从而 \(b_d\) 严格递减，且 \(p_d\) 最高两项系数异号。

对 \(d\ge2\) 且 \(q=2d-1\) 为素数，将 \(\log q\) 视为形式自变量。驻点性质给出
\[
 \frac{\partial b_d}{\partial\log q}=-2[x^d]p_d\,[x^{d-1}]p_d>0.
\]
因为 \(q\) 在 \(2,\ldots,2d\) 中只有一个倍数，且极小多项式的参数导数是可允许的变分。
若采用 [OpenAI 的 Schanuel 预印本](https://raw.githubusercontent.com/openai/math/main/preprints/Schanuels-conjecture-December-11-2026/build/main.tex) 的主结论，则全部上述 \(b_d\) 在 \(\mathbb Q(\pi)\) 上代数独立。因为按 \(d\) 递增时，每一步都是新超越元 \(\log q\) 的非常数有理函数，而此前各项只用较小素数的对数。此论证对极限的算术性质尚无结论。
## 灵敏度

在 \(2d-1\) 为素数时，上述导数为 \(16^{d+o(d)}\)。令 \(n=d-1\)，写 \(p_d=xR_n/R_n(1)\)，其中 \(R_n\) 为首一正交多项式。记 \(d\mu=xK(-\log x)dx\)，则正交测度为 \((1-x)d\mu\)。在两种测度的任一种下，次数 \(n\) 的多项式的最大模至多为其二范数的多项式倍。事实上最大点附近有长度 \(\gg n^{-2}\) 的区间使绝对值至少为最大模一半，而两测度的密度均有下界 \(c x(1-x)^8\)。

首一正交多项式在第二种测度下的范数不超过首一切比雪夫多项式的范数，故
\(\|R_n\|_\infty\le n^{O(1)}4^{-n}\)。
由 \((R_n(x)-R_n(1))/(1-x)\) 的正交关系得
\(\int R_n^2\,d\mu=R_n(1)\int R_n\,d\mu\)。
故 \(R_n(1)\gg\|R_n\|_{L^2(\mu)}\ge n^{-O(1)}4^{-n}\)，最后用首一多项式的切比雪夫下界。于是 \(R_n(1)=4^{-n+o(n)}\)。根之和至多为 \(n\)，至少为 \(1-R_n(1)\)，故导数是 \(2\sum_{\alpha:R_n(\alpha)=0}\alpha/R_n(1)^2=16^{d+o(d)}\)。

因此在把新对数坐标单独作为变量的模型中，函数值收敛没有提供一致的一阶变化界。这里的微分是实变量灵敏度，并未构造任何算术伽罗瓦作用。



