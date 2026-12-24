# 多个 Euler 阶乘级数的多项式同余

固定互异非零有理数 \(b_i\)。令 S 为所有分子分母素因子，A 为 \(N!\) 去掉 S 部分。写
\[
 T_i=\sum_{j<N} j!(-b_i)^{-j}\pmod A .
\]
取任意固定的有限非空单项式集 \(\mathcal M\)，要求每个单项式的全部因子都属于该集，令 \(m=|\mathcal M|\)。则在整数系数向量空间中，同余
\[
 H(T_1,\ldots,T_r)=0\bmod A,\qquad
 \operatorname{supp} H\subseteq\mathcal M
\]
定义的格，其全部逐次极小值均为 \((N!)^{1/m+o(1)}\)。这是[单组比较](gamma_cm_dickmanpairmixedbinary_zh.md)中只指定一条同余的多变量版本。

## 不变子空间引理

在 \(\mathbb C(x)\) 上以 \(\mathcal M\) 为基，定义
\[
 \nabla=\theta_x+\sum_i((1+b_ix)Y_i-b_i x)\partial_{Y_i}.
\]
任一非零稳定子空间都包含常数多项式 1。

取稳定子空间内总次数最小且该次数项数最少的向量 P，设次数为 d。将其中一项 \(Y^\alpha\) 的系数归一为 1。减去对角作用，必有
\(\nabla P=(d+x\sum_i b_i\alpha_i)P\)，否则与最小性矛盾。所以其余最高次项的系数 f 满足 \(\theta f=x c f\)，c 为常数。非零有理函数解要求 \(c=0\)，f 也为常数。

若 \(d>0\)，取 \(\alpha_i>0\)。在 \(Y^{\alpha-e_i}\) 次，来自最高次项的贡献只能来自 \(\alpha\)，因为另一个可能的来源会要求两个 b 相等。相应系数 g 满足
\[
 \theta g-(1+b_ix)g=b_ix\alpha_i.
\]
此方程无有理解。无穷远处的形式解必须为 \(-\alpha_i\widehat F_i\)，其中 \(\widehat F_i=\sum_{l\ge0}l!(-b_i x)^{-l}\)，按阶乘增长可知不收敛。故 \(d=0\)，引理成立。

## Padé 行和次数

取 \(J=\lceil N/m\rceil+\lceil N/\sqrt{\log N}\rceil\)，未知式 \(P(x;Y)\) 的 x 次数至多 J，Y 支撑在 \(\mathcal M\)。要求
\[
 P(x;\widehat F)=O(x^{J-N})
\]
作为无穷远形式展开成立。用[对称幂](gamma_cm_dickmanpairmixedsym_zh.md)的阶乘基计数，仅有 N 条方程。不同 \(b_i\) 额外需要固定整数的 \(O(N)\) 次幂清分母。得到阶乘基系数为整数且高度 \(\exp(o(N\log N))\) 的非零解。

设连续提升 \(\nabla^j P\) 在 \(\mathbb C(x)\) 上张成维数 h 的空间。前 h 行独立，因为遇到第一处依赖后张成空间即稳定。由引理，这些行的张成包含 1。因此可取含常数列的非零 h 阶子式，且任一不含常数列的 h 阶子式均为零。将所选子式的常数列替换成整行的 \(Y=\widehat F\) 取值，行列式不变。新列是 \(\theta^j[P(x;\widehat F)]\)，故
\[
 0\le hJ-N+O_m(1).
\]
这迫使 \(h=m\)。满阶行列式次数为 \(o(N)\)，在 1 处用 \(o(N)\) 次提升取得独立行。

按对称幂的整除证明乘 \(J!\exp(O(N))\) 量级的适当整数，所得各行在 1 处成为格中的整数多项式，高度为 \((N!)^{1/m+o(1)}\)。因有常数项，格指数正是 A，故最小向量下界由行列式给出。特别地，不存在固定的非零有理多项式在所有充分大素数处同时消去这些级数。本结论不对某个指定的 p 作超越性断言。
