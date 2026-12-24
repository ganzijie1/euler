# 三个逐次极小值与短向量的变化

沿用[三维格](gamma_harmonic_lattice_zh.md)，分别记两组格的欧氏逐次极小值为 \(\lambda_i(t,j)\)，\(i=1,2,3,\ j=1,2\)。设
\[
 b_i(t,j)=\log_V(\lambda_i(t,j)/U).
\]
引用 [OpenAI 曲线周期整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L172-L184) 关于 \(\log2\) 的无理性指数推论。以下得到
\[
 \begin{array}{ll}
 \gamma\in\mathbb Q:& (b_1,b_2,b_3)\to(0,3/2,3/2)\quad(j=1,2),\\
 \gamma\notin\mathbb Q:&
 \displaystyle\max_{j=1,2}\limsup_{t\to\infty} b_1(t,j)\ge3/4 .
 \end{array}
\]
第二行中，至少有一个固定的 \(j\) 在无穷多个尺度上满足 \(b_2-b_1=o(1)\)。

## 统一的估计

记 \(A=33/16\)，即 \(U=V^A\)。用 \(\alpha=\log2,\ \beta=\gamma^j\)。对三元组 \((u,v,w)\) 的格向量长度除以 \(U\)，与
\[
 B=\max(V^{1-A}|u|,\ |v|,\ V^{A+2}|u\alpha+v\beta-w|)
\]
相差至多固定倍数。因为第三个整数坐标与 \(T(u\alpha+v\beta-w)\) 之差为 \(O(|u|+|v|)\)，由前两个格坐标控制。该比较对任意整数向量统一成立。

由 Minkowski 第二定理和格行列式，
\[
 b_1+b_2+b_3=3+o(1),\qquad b_1\le1+o(1).
\]
若 \(v=0\) 且向量非零，则 \(B\ge V^{3/2-o(1)}\)。确实若 \(u=0\) 则直接成立，否则对 \(|u|\le V^{A+1}\) 应用 \(\|u\alpha\|\gg_\eta |u|^{-1-\eta}\) 并将第一、三项相乘。更大的 \(|u|\) 用第一项即可。故首向量必有 \(v\ne0\)，进而 \(b_1\ge-o(1)\)。

对达到前两个极小值的独立向量，若第二个向量也有 \(v'\ne0\)，则
\[
 |(uv'-u'v)\alpha-(wv'-w'v)|\le
 2BB' V^{-A-2},\qquad |uv'-u'v|\le2BB'V^{A-1}.
\]
两整数系数不能同时为零。若第一系数为零，左侧至少为 1。否则由无理性指数界得 \((BB')^2\ge V^{3-o(1)}\)，这里 \(B,B'\) 由极小值乘积知至多为 \(V\) 的固定幂。合并 \(v'=0\) 情形得到
\[
 b_1+b_2\ge 3/2-o(1),\qquad b_3\le3/2+o(1).
\]

## 两种极限

有理时取 \(u=0,v=\operatorname{den}(\beta),w=v\beta\) 即知 \(b_1\to0\)。上面的不等式迫使其余两项同时趋于 \(3/2\)。该形状与体积约束相容。

若 \(\gamma\) 无理，取使 \(1,\alpha,\beta\) 有理线性无关的 \(j\)。相邻尺度间同一个三元组的 \(B\) 值相差至多绝对常数倍，因 \(V\) 仅乘上固定的 \(2^{16}\)。于是首极小值除以 \(U\) 后也满足这个比较。首向量对应的本原三元组必有无穷多次变化，否则固定的非零三元组满足 \(u\alpha+v\beta-w=0\)。发生变化时，将下一尺度对应三元组放到当前格，得到与当前首向量独立且长度至多为固定倍首极小值的向量。因此 \(b_2-b_1=o(1)\)，代入乘积下界得 \(b_1\ge3/4-o(1)\)。

[格程序](verify_gamma_harmonic_lattice.py)复核了 26 次整数基变换的行列式、矩阵等式和首行长度上界。连续的 \(t=1,\ldots,6\) 给出两组共 10 次相邻首行方向变化。程序检查的是 LLL 约化基首行，未要求它恰为最短向量。
