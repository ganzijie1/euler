# 二次幂平移时大相关值的间隔与首次出现位置

以 [OpenAI 整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 给出的 \(\log2\) 无理性指数 2 为前提。令
\[
 F(t)=\sum_{h\ge1}2^{-h}\cos(2\pi ht)
 =\frac{2\cos(2\pi t)-1}{5-4\cos(2\pi t)}.
\]
取 \(N\ge 4,\ L=\lceil\log_2N\rceil,\ J=\lfloor N/L\rfloor\)，令 \(U\) 在 \(0,\ldots,N-1\) 均匀，\(V_1,\ldots,V_L\) 在 \(0,\ldots,J-1\) 各自均匀，彼此独立。写 \(n=N+U+\sum V_i\)，令
\[
 B_m(N)=\mathbb E[F(2nH_n)F(nH_{2^m n^2})],\qquad m\ge0.
\]
这是代数数的有限加权和。取足够大的绝对常数 \(C\)，称满足 \(|B_m(N)|>C/\sqrt N\) 的 \(m\) 为例外。则对任意固定 \(\epsilon>0\)，充分大时有以下结论。

* 任意两个不同例外之间距离至少 \(N^{1-\epsilon}\)。
* 每段长度 \(\lceil N^{1+\epsilon}\rceil\) 的非负整数都含有 \(B_m(N)>1/20\) 的下标。
* 若 \(\gamma\) 有理，0 最终是例外，从 1 开始计的首个例外位置为 \(N^{1+o(1)}\)。

## 必要条件

沿用[相关极限的二阶导数估计](gamma_correlation_zh.md)，先固定全部 \(V_i\)，对长度为 \(N\) 且包含于 \([N,3N]\) 的区间求和。傅里叶系数指数衰减，故对所有 \(m\ge0\) 一致有
\[
 B_m(N)=\frac12\sum_{h\ge1}4^{-h}\Re\mathbb E\,e(hn(\gamma-m\log2))+O(N^{-1/2}).
\]
若 \(1\le h\le L\) 全有 \(\|h(\gamma-m\log2)\|\ge1/J\)，各短区间的几何和归一化后至多 \(1/2\)，相乘给 \(2^{-L}\)。尾部为 \(O(4^{-L})\)。故例外必有 \(1\le h\le L\) 满足
\[
 \|h(\gamma-m\log2)\|<1/J.
\]
对于两个不同例外 \(m,m'\) 及其 \(h,h'\)，可得
\[
 \|hh'(m-m')\log2\|\le2L/J.
\]
若 \(0<|m-m'|\le N^{1-\epsilon}\)，用 \(\|d\log2\|\gg_\delta d^{-1-\delta}\) 取足够小的正 \(\delta\) 即矛盾。

## 充分条件

若 \(\|\gamma-m\log2\|\le1/(100N)\)，则第一谐波至少 \( \cos(6\pi/100)/8\)，所有其余项的总绝对值至多 \(1/24\) 加 \(O(N^{-1/2})\)，故最终 \(B_m(N)>1/20\)。

取 \(\log2\) 的首个分母 \(q>200N\) 的连分数收敛分数 \(a/q\)。无理性指数 2 给 \(q=N^{1+o(1)}\)。任意连续 \(q\) 个下标从首项起按 \(a/q\) 作等距近似，误差小于 \(1/q\)，故必有点距目标至多 \(3/(2q)<1/(100N)\)。若 \(\gamma\) 有理，\(m=0\) 在极限式中保留全部分母倍数的谐波，给出固定正极限，由间隔和覆盖即得第三条。

## 尚缺

若能找到某个 \(\epsilon>0\) 使无穷多个 \(N\) 有 \(1\le m\le N^{1-\epsilon}\) 的例外，便可证明 \(\gamma\) 无理。该充分条件要求对 \(\gamma\) 与 \(\log2\) 的非齐次逼近有幂次改进。它对几乎所有实目标都不成立，不能把高频出现当作合理预期。事实上对二次幂区间 \(X\le N<2X\)，必要条件给出的目标集合测度至多 \(O(X^{-\epsilon}\log^2 X)\)，对 \(X=2^j\) 求和有限。
