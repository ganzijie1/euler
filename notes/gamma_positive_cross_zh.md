# Laguerre 逼近的四点行列式与最简分母

沿用[正矩](gamma_positive_laguerre_zh.md)记号，令 \(t_i=p_i/Q_i\)，\(D_i\) 为其最简正分母。对充分大的 \(a<b<c<d\)，有
\[
 D_a D_b D_c D_d\ \ge\ \frac{a!}{C(4d)^{(b-a)+(c-a)+(d-a)}}
\]
其中 C 为绝对常数。因而任意 \(0<\eta<1/4\)，
\[
 \#\{2\le i\le X:\log D_i<\eta i\log i\}=O_\eta(\log X).
\]
确实把下标分入公比 \(1+\delta\) 的几何区间，取 \(4\eta(1+\delta)+3\delta<1\)，每段至多有三个充分大的例外。

## 实数行列式

设 \(z_i=P_i/Q_i\) 为 [Gompertz 逼近](gamma_gompertz_congruence_zh.md)。由 \(P_0=0,P_1=1\) 和 Q 的齐次递推，
\[
 h_i=z_{i+1}-z_i=(i!)^2/(Q_iQ_{i+1}),\qquad
 t_i=\gamma+e^{-1}(G-z_i)+\epsilon_i,\quad\epsilon_i=C_i/Q_i.
\]
有 \((i+1)Q_i\le Q_{i+1}\le2(i+1)Q_i\)，分别由正项和及递推得到。因此 \(1/8\le h_{i+1}/h_i\le1\)，且 \(\epsilon_{i+k}/\epsilon_i\le(i+1)^{-k}\)，这里用到 \(C_i\) 为单位区间正矩。又 \(Q_i/i!\le e^{2\sqrt i}\)，由二项和直接比较指数级数平方得到。于是 \(\epsilon_i/h_i\to0\)，任意两点间 t 对 z 的割线斜率一致趋于 \(-1/e\)。

考察四行 \((1,z_i,t_i,z_i t_i)\) 组成的行列式。把第三列改为 \(\epsilon_i\) 后按这列展开。对任意 \(i<j<k\)，其余三列的子式等于
\[
 (z_j-z_i)(z_k-z_i)(z_k-z_j)(-1/e+o(1)).
\]
这是因为 \(z t\) 中除二次多项式外的 \(z\epsilon\) 对 z 的二阶差商为 \(O(\epsilon_i/(h_i h_{i+1}))=o(1)\)，后者由 \(Q_i/i!\) 的上界和 \(C_i\) 有界得到。

记删去第 i 行的 Vandermonde 乘积为 \(V_i\)。若 \(i=a+k>a\)，则
\[
 V_i/V_a=\prod_{j\ne a,i}\frac{z_j-z_a}{|z_j-z_i|}
 \le (1+k\,8^k)^2.
\]
当 \(j<i\) 用 \(z_i-z_j\ge h_{i-1}\)，当 \(j>i\) 用 \(z_j-z_i\ge h_i\)。故其余三项相对首项总共为 \(O(1/a)\)。行列式非零且绝对值为 \(O(1/a!)\)。

## 整数行列式

从 a 与 \(a+1\) 出发，用齐次递推的两组标准初值生成整数 \(U_i,V'_i\)。有
\[
 (Q_i,P_i)=(U_i,V'_i)
 \begin{pmatrix}Q_a&P_a\\Q_{a+1}&P_{a+1}\end{pmatrix}.
\]
右侧矩阵行列式为 \((a!)^2\)。把上述四行分别换成 \((U_i,V'_i,t_i U_i,t_i V'_i)\)，行列式乘以
\(\prod Q_i/(a!)^4\)。由 \(Q_a/a!\le e^{2\sqrt a}\) 这里会多出次指数因子。为保留开头的精确形式，利用首项估计中 \(V_a\le(G-z_a)^3\)，且
\[
 G-z_a\le 1/(Q_a/a!)
\]
由正积分公式直接得到。再用 \(\epsilon_a\le C_0/Q_a\)，这四个因子足以抵消 \((Q_a/a!)^4\)。其余 \(Q_i/Q_a\le(2d)^{i-a}\)。最后每行乘以 \(D_i\) 得非零整数行列式，故得所述下界。

## 意义

此处 \(t_i-\gamma\ge e^{-1}h_i\ge e^{-O(\sqrt i+\log i)}\)。因此用 \(D_i(t_i-\gamma)\to0\) 证明无理性的子列，在前 X 项中至多有 \(O(\log X)\) 项。即使分数经过任意约分也有这一限制。

## 再利用传播矩阵的整除性

还可将开头右端乘上 \((b!/a!)^2\)。沿前两列展开清分母后的整数行列式，每项都含一个下标不少于 b 的两行小行列式 \(\det((U_i,V'_i),(U_j,V'_j))\)，其中 \(b\le i<j\)。从 \(i,i+1\) 递推到 j 是整数线性组合，而相邻两行行列式为 \((i!/a!)^2\)，故所有项都被 \((b!/a!)^2\) 整除。

[有理数检查](check_gamma_positive_cross.py)包括 \(5,\ldots,21\) 中的所有四元组和另外 400 个固定种子的随机四元组。共 2780 组，整数行列式均为负且有上述整除性。
