# 积分自动为整数的 digamma 逼近

令 \(F=\psi(1+x)+\gamma\)，\(G(x)=\log\Gamma(1+x)+\gamma x\)，则 \(G'=F,\ G(0)=0,\ G(1)=\gamma\)。令 \(\rho=3+\sqrt8\)。固定 \(0<c<\sqrt{\log\rho}\)。对所有充分大的 \(n\)，存在 \(1\le q<\rho^n\) 和次数至多 \(n\) 的整系数多项式 \(H\)，满足
\[
 H(0)=0,\quad H'(0)=0,\quad H'(1)=q,\quad
 \|qF-H'\|_{[0,1]}\le\exp(-c\sqrt{n\log n}).
\]
因此 \(|q\gamma-H(1)|\) 也满足同一上界。这个构造允许该差为零。

## 端点的联合取整

取 \(c<c_1<\sqrt{\log\rho}\)，\(h=\lfloor 2c_1\sqrt{n/\log n}\rfloor\)，\(U=n/h\)，并令 \(L=\operatorname{lcm}(1,\ldots,h)\)。在 0 附近有
\[
 G(x)=\sum_{j\ge2}g_jx^j,\quad g_j=(-1)^j\zeta(j)/j,\qquad
 G(1+x)=G(x)+\gamma+\log(1+x).
\]
用抽屉原理，同时对 \(\gamma,g_2,\ldots,g_{h-1}\) 作逼近。将 \(\gamma\) 记作第 0 项。对第 \(j\) 项分割单位区间为 \(\lceil U^{h-j}\rceil\) 等份，考察这些实数乘 \(0,L,2L,\ldots\) 后的小数部分。由同一格中的两点之差得到正整数 \(q\)，它被 \(L\) 整除，且
\[
 \|q\gamma\|_{\mathbb R/\mathbb Z}\le U^{-h},\qquad
 \|q g_j\|_{\mathbb R/\mathbb Z}\le U^{j-h}\quad(2\le j<h),
 \quad\log q\le(c_1^2+o(1))n .
\]
最后一式由 \(\tfrac12 h(h+1)\log U+O(h\log h)\) 得到。在两端取最近整数作为 \(qG\) 的 Taylor 系数目标值，取到 \(h-1\) 次。由于 \(L\mid q\)，平移产生的对数项系数均已为整数，两端误差满足相同上界。

## 实多项式与端点修正

选固定 \(R\) 满足 \(e^{c_1^2}<R<\rho\)。截断 \(qG\) 的 Chebyshev 展开到次数 \(n\)，得到实多项式 \(A\)。在区间及其两端的某个固定小复邻域，误差均为 \(O(e^{-\delta n})\)，其中 \(\delta>0\)。确实，在外椭圆参数 \(R\) 上 \(G\) 解析，在参数 \(1<R_0<R/e^{c_1^2}\) 的内椭圆上尾项为 \(O(q(R_0/R)^n)\)。由 Cauchy 估计，前 \(h\) 个端点系数的误差仍为指数小。导数在区间上的误差也如此。

对 \(0\le j<h\) 定义
\[
 B_j(x)=\sum_{i=j}^{h-1}\binom{n-j}{i-j} x^i(1-x)^{n-i}.
\]
二项式展开给出 \(B_j(x)=x^j+O(x^h)\)，且在 1 处至少有 \(h\) 重零点。又
\[
 0\le B_j(x)\le(h/n)^j
\]
因为相对于 \(\binom ni x^i(1-x)^{n-i}\) 的系数比为 \(\binom ij/\binom nj\le(h/n)^j\)。用 \(B_j(x)\) 及 \((-1)^jB_j(1-x)\) 将两端系数修正为指定整数，所得改变量的范数为 \(O(hU^{-h})\)。

## 内部系数取整

在 \(x^i(1-x)^{n-i}\) 基下，两端各 \(h\) 个系数已为整数，由两端 Taylor 展开的单位三角性可知。对其余系数四舍五入。对于 \(h\le i\le n-h\)，基函数的最大值至多为 \((h/n)^h\)，由 \(x=i/n\) 处的取值即得。故此次改动至多 \(nU^{-h}\)。两次多项式改动的导数范数合计由 Markov 不等式控制在 \(O(n^3 U^{-h})\)。由 \(h\log U=(c_1+o(1))\sqrt{n\log n}\) 得证。

## 至少一次变号是必然的

更一般地，取任意 \(P\in\mathbb Z[X]\) 次数至多 \(n\)，\(q\ge1\) 为整数。若 \(E=qF-P\) 满足 \(\|E\|_\infty=o(n^{-3})\)，则有 \(E(0)=E(1)=0\)，因为端点值都是整数。由[端点估计](gamma_quadrature_endpoint_zh.md)的导数界，\(\|E'\|_\infty=o(1)\)。由 \(F'(0)=\zeta(2),\ F'(1)=\zeta(2)-1\) 知
\[
 E'(0)-E'(1)=q-P'(0)+P'(1)\in\mathbb Z .
\]
因此最终两端导数相同。由 \(\zeta(2)=\pi^2/6\) 无理知此公共导数非零。于是误差在两端内侧符号相反，必有奇数次变号。

上文 \(P=H'\) 给出的误差也满足这个限制。若 \(\gamma\) 有理，则因 \(q\) 被 \(L\) 整除，最终 \(q\gamma\) 为整数，并且必等于 \(H(1)\)。此时必然发生的变号容许正负积分恰好抵消。
