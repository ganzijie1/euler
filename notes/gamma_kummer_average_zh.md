# 用整数倍的对数项达到同时逼近的平方根尺度

设 \(Q=2^m,\ N=Q^5,\ L=H_{2N}-H_N,\ G=H_N-5mL\)，记
\[
 F_m(a)=\min_{1\le d\le Q}\max(\|dG\|,\|daL\|).
\]
任取固定 \(0<\epsilon\le1\)，令 \(A=\lfloor Q^{1+\epsilon}\rfloor\)。以 [OpenAI 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 推出的 \(\log2\) 无理性指数 2 为前提，有以下判据。

* 若 \(\gamma\) 有理，所有 \(1\le a\le A\) 均有 \(F_m(a)\ll_\gamma Q^{-1}\)。
* 若 \(\gamma\) 无理，无穷多个 \(m\) 上，至少一半 \(1\le a\le A\) 满足 \(F_m(a)>1/(1024\sqrt Q)\)。

由二维抽屉原理，所有 \(a\) 都有 \(F_m(a)\ll Q^{-1/2}\)，所以第二个结论的量级不能进一步提高。

## 证明

置 \(\alpha=\log2\)。用 \(\gamma,\alpha\) 代替 \(G,L\)，导致最小值变化至多 \(O((m+A)Q^{-4})=O(Q^{-2})\)。若 \(\gamma\) 有理，限制 \(d\) 为其分母的倍数，再对第二个坐标作 Dirichlet 逼近即可。

若 \(\gamma\) 无理，取无穷多个 \(Q\)，使其某个收敛分母 \(q\) 满足 \(Q\le q<2Q\)。对
\[
 T=\{d\in[1,Q]\cap\mathbb Z:\|d\gamma\|\le 1/(512\sqrt Q)\}
\]
有 \(|T|\le\sqrt Q\)（充分大时）。事实上，代入该收敛分数时每点移动至多 \(1/Q\)，相应的模 1 网格点两两不同。

置 \(B=\lceil64\sqrt Q\rceil\)。由几何级数，对 \(\|y\|\le1/(512\sqrt Q)\)，有
\(4B^{-2}|\sum_{j=1}^B e^{2\pi i j y}|^2\ge1\)。
对 \(d\in T,\ 1\le a\le A\) 取 \(y=ad\alpha\) 展开，满足该条件的配对数至多为
\[
 4A|T|/B+\frac8B\sum_{h\le B}\sum_{d\le Q}
 \frac1{\|hd\alpha\|}.
\]
记 \(Y=BQ\)。每个 \(k=hd\le Y\) 的重数至多 \(Y^{o(1)}\)。由无理性指数 2，\(k\alpha\bmod1\ (0\le k\le Y)\) 的间距至少 \(Y^{-1-o(1)}\)。从零向两侧按距离求和，双重和至多 \(Y^{1+o(1)}\)。故总数至多 \(A/16+Q^{1+o(1)}<A/2\)，得证。

该论证用到了 \(\gamma\) 有无穷多个收敛分母。仍需直接从有理数 \(G,L\) 验证足够多的层具有上述分离现象。

## 每个系数只允许任意小的固定幂

固定 \(0<\rho\le1\)，取整数 \(l>1/\rho\)，选不同素数 \(p_1,\ldots,p_l\)。将 \(aL\) 换成
\[
 \sum_{i=1}^l a_i (H_{p_iN}-H_N),\qquad
 1\le a_i\le A=\lfloor Q^\rho\rfloor.
\]
上述两结论仍成立，第二个结论的比例针对全部 \(A^l\) 个向量。

事实上，写 \(\alpha_i=\log p_i\)，由整数子空间定理
\[
 \prod_i\|k\alpha_i\|\ge k^{-1-o(1)}.
\]
若有固定指数的节省，则把 \(k\) 与 \(k\alpha_i\) 的最近整数作坐标，在无穷位取出各误差与 \(k\)。无穷子列上必有固定有理线性关系，除以 \(k\) 后与 \(1,\alpha_1,\ldots,\alpha_l\) 的有理线性无关性矛盾。后者来自唯一分解与 Hermite–Lindemann 定理。

于是
\[
 \sum_{1\le k\le Y}\prod_i\|k\alpha_i\|^{-1}\le Y^{1+o(1)}.
\]
为证此式，取各坐标的带符号最近整数余差，按符号及距离零的二进区间分成 \(O_l((\log Y)^l)\) 个盒子。任意非空盒子的体积 \(V\gg_l Y^{-1-o(1)}\)，每项权重 \(O_l(1/V)\)。任意两点的坐标差的绝对值乘积也至少 \(Y^{-1-o(1)}\)，故沿第一坐标把盒子分成 \(O(1+V Y^{1+o(1)})\) 个体积更小的子盒后，每盒至多一点，即得所需估计。

前面的几何级数展开对各坐标独立求和，非零频率贡献至多
\[
 \frac8B\sum_{h\le B}\sum_{d\le Q}\prod_i\|hd\alpha_i\|^{-1}\le Q^{1+o(1)}=o(A^l).
\]
主项至多 \(A^l/16\)，完成证明。

## 限制到平方根附近的素数倍

取 \(A=Q^{1/2+\epsilon}\)，固定 \(0<\epsilon<1/2\)，令
\(\Delta=1/(100\sqrt{Q\log Q})\)。
若 \(\gamma\) 无理，在上述收敛分母给出的无穷多个 \(m\) 上，至少一半的素数 \(A<a\le2A\) 满足 \(F_m(a)>\Delta/2\)。

事实上，\(\|d\gamma\|\le\Delta\) 的 \(d\le Q\) 至多有 \(4\Delta Q+2\) 个。若还满足 \(\|ad\alpha\|\le\Delta\)，则对最近整数 \(b\) 有
\[
 |d\alpha-b/a|\le\Delta/A.
\]
分数 \(b/a\) 必既约，否则 \(a\) 为素数意味着 \(b/a\) 为整数，而 \(\|d\alpha\|\gg Q^{-1-o(1)}\) 与 \(\Delta/A\) 的上界矛盾。对每个固定 \(d\)，不同素数分母给出的分数间距至少 \(1/(4A^2)\)，因此至多有 \(1+8A\Delta\) 个素数命中。总计不超过
\[
 (4\Delta Q+2)(1+8A\Delta)<\frac{A}{100\log Q}
\]
（充分大时）。用素数定理及调和数替换误差即得。

## 同时保留平方根精度

仍取 \(A=Q^{1/2+\epsilon}\)，固定 \(0<\epsilon<1/2\)。存在常数 \(c_\epsilon>0\)，使 \(\gamma\) 无理时，无穷多层至少有 \(c_\epsilon A\) 个整数 \(a\in(A,2A]\) 满足
\[
 F_m(a)>c_\epsilon/\sqrt Q .
\]
考虑 \(a=lp\)，其中 \(1\le l\le Q^{\epsilon/3}\)，\(p\) 为素数。这里 \(p>A/Q^{\epsilon/3}>\sqrt{2A}\)，故分解唯一。由素数定理对每个 \(l\) 的区间 \((A/l,2A/l]\) 计数后求和，候选个数至少 \(b_\epsilon A\)，其中 \(b_\epsilon>0\)。

令 \(\Delta=c/\sqrt Q\)。若 \(\|ad\alpha\|\le\Delta\) 且最近整数 \(b\) 被 \(p\) 整除，则
\[
 \|ld\alpha\|\le\Delta/p\ll Q^{-1-2\epsilon/3},
\]
与 \(ld\le Q^{1+\epsilon/3}\) 及无理性指数 2 矛盾。因此 \(b/a\) 约分后分母 \(r\ge p>Q^{1/2+2\epsilon/3}\)。对每个固定 \(d\)，按 \(R\le r<2R\) 的二进段计数。每段有至多 \(1+8R^2\Delta/A\) 个不同分数，每个分数对应至多 \(2A/R\) 个 \(a\)。加总给出
\[
 O(AQ^{-1/2-2\epsilon/3}+A\Delta).
\]
在收敛分母提供的层上，需考虑的 \(d\) 至多 \(4\Delta Q+2\) 个。故配对数至多为 \(O(c^2 A)+o(A)\)。取足够小的固定 \(c\) 后，至少半数候选留下。将调和数替换误差计入即得。
