# 任意有符号整系数权重的下界

沿用[权重限制](gamma_ein_filter_limit_zh.md)中的 \(a=b-1,\ x=2^b,\ y=x/2,\ n=x+(a/b)y\)，以及
\[
 T(w)=P(w)e^{w^a+w^b}\big(b f(w^a)-a f(w^b)-\gamma\big).
\]
设 \(P\) 为任意非零复多项式，次数 \(D\le Cn\)，设 \(S=\max_{|w|=2}|P(w)|\)。则当 \(b\) 足够大，存在
\[
 bn/10\le M\le 5bn,\qquad m=\lfloor M/a\rfloor
\]
满足
\[
 m!|[w^M]T|\ge S\exp\big(x-y-O_C(n\log b/b)\big).
\]
整系数时 \(S\ge1\)。这次无需 \(P(2)\ne0\)。下界也适用于尚未消去公因数、再乘以 \(1,\ldots,m\) 的最小公倍数后的线性形式。只保证至少一个下标。

## 选取圆弧

设 \(2e^{i\theta_0}\) 为 \(P\) 的最大模点，\(-\pi\le\theta_0\le\pi\)。取离 \(b\theta_0\) 最近的非零 \(2\pi l\)，距离至多 \(2\pi\)。置 \(\eta=b^{-1/2},\ \alpha=a/b\)。在 \(u=2\pi l+t\) 的坐标下，两个自变量为
\[
 X=xe^{it},\qquad Y=ye^{i(\alpha t-2\pi l/b)}.
\]
在 \(|t|\le 5\eta\) 内能找到长度为 \(\eta\) 的区间，使 \(\cos(\alpha t-2\pi l/b)\) 恒大于 \(\eta/4\) 或恒小于 \(-\eta/4\)。因为充分大时至多遇到一个余弦零点的邻域，排除的总长小于 \(2\eta\)。

将 \(P(2e^{iu/b})\) 除以在最大模点的值，在该区间取实部并作等距插值，基点取 \(b\theta_0\)。取 \(k=\lceil100(C+1)n/b\rceil\) 个节点。由 Cauchy 系数界，余项至多 \((D+1)(8eD/(bk))^k=o(1)\)。由[插值基函数估计](gamma_ein_filter_limit_zh.md)，某个节点满足
\[
 |P|\ge S\exp(-O_C(n\log b/b)).
\]

## 负实部时的端点贡献

若 \(\Re Y>y\eta/4\)，则 \(Y\) 的主辐角为 \(\alpha t-2\pi l/b\)，因为 \(|2\pi l/b|\le\pi+2\pi/b\)。由 \(E_1(z)=\int_1^\infty e^{-sz}ds/s\) 可知括号为 \(-2\pi il+o(1)\)。

若 \(\Re Y<-y\eta/4\)，令 \(R=-\Re Y\)。则
\[
 e^Y f(Y)=\int_0^1\frac{e^Y-e^{sY}}{1-s}\,ds
 =\frac1Y+O(R^{-2}+(1+|Y|)e^{-R/2}).
\]
事实上，在 \([0,1/2]\) 上将 \(1/(1-s)\) 换成 1，误差由 \(2\int_0^\infty se^{-Rs}ds\) 及指数小项控制。在 \([1/2,1]\) 上用分子的一阶导数估计。因 \(|Y|/R^2=o(1)\)，而 \(f(X)=O(\log x)\)，得到
\[
 e^Y(b f(Y)-a f(X)-\gamma)=(1+o(1))b/Y.
\]
两种情形均有 \(\Re X\ge x-O(n/b)\)。从而 \(\max_{|w|=2}|T(w)|\ge S\exp(x-O_C(n\log b/b))\)。

## 系数和阶乘

对固定实数 \(h\)，取半径 \(2e^{h/b}\)，以调和数 \(H_j\le j\) 逐项估计可得
\[
 \sum_M|[w^M]T|2^M e^{hM/b}
 \le S\exp(xe^h+ye^{\alpha h}+O_{C,h}(n/b+\log n)).
\]
下尾取 \(h=-2\)，得到指数至多 \((e^{-2}+0.2+o(1))n\)。上尾取 \(h=1\)，得到 \((e-5+o(1))n\)。二者均严格低于 \(x\sim2n/3\)。窗口中至多 \(5bn+1\) 项，故某一项 \(2^M|[w^M]T|\) 至少为 \(S\exp(x-O_C(n\log b/b))\)。最后利用
\[
 2^M/m!\le 2^a y^m/m!\le 2^a e^y
\]
便得结论。
