# 小系数的同时逼近与例外整数

沿用[代入秩](gamma_orbit_harmonic_rank_zh.md)的 \(F\)。存在固定 \(\delta,c,C>0\)，使对每个充分大的 \(X\) 和 \(H=\lfloor X^\delta\rfloor\)，在 \(X\le n\le2X\) 内除去 \(O(H)\) 个整数，对所有非零整数向量 \(a\) 均有
\[
 \|a\|_\infty\le X^{cH}\quad\Longrightarrow\quad
 |F(n)a|\ge X^{-CH}.
\]

## 构造不同次数的短行

固定足够大的整数 \(B\)，置 \(D_j=B^jH,\ 1\le j\le s+1\)。在每个区间 \([D_j,2D_j]\) 内选一个非零整系数多项式 \(Q_j\)，其非零项次数全部在该区间，要求 \(Q_j\in V(2D_j,H)\)。这是 \(D_j+1\) 个未知量、至多 \(sH\) 个整数方程，清分母后的矩阵高度至多 \(\exp(O_B(H\log H))\)。用边长 \(\lceil\exp(C_BH\log H)\rceil\) 的整数盒，取 \(C_B\) 充分大，比较盒中点数及其像数得到所求短解。记行
\[
 U_j=(Q_j,[Q_j\widehat F_1]_{\ge0},\ldots,[Q_j\widehat F_s]_{\ge0}).
\]
统一清分母后高度仍为 \(\exp(O_B(H\log H))\)。

## 每次都增加一维

第一行非零。若前 \(j-1\) 行线性无关，取一个非零整多项式列 \(R\) 与它们正交，次数至多 \(2sD_{j-1}\)。可由某个非零子式再加一列作余子式得到。若 \(U_j\) 在前面各行的有理函数张成空间内，则 \(U_jR=0\)。因此
\[
 \operatorname{ord}_{1/T}(Q_j\widehat F R)\ge H+1-\deg R .
\]
另一方面[消失阶界](gamma_orbit_harmonic_zero_zh.md)给出
\[
 \operatorname{ord}_{1/T}(Q_j\widehat F R)\le C_0(\deg R+1)-D_j .
\]
取 \(B>4(s+1)(C_0+1)\) 就有矛盾。故全部行满秩。

## 代入

行列式次数为 \(O_B(H)\)，故至多有同样数量的例外整数。对其余代入点，使用前篇的 Binet 余项及固定次数乘积。只需 \(2D_{s+1}+H+2=o(X)\)，因为单个系数至多 \(\exp(O(l\log(l+1)))\)，当 \(\delta\) 足够小时所有截断的项绝对值和一致有界。得到
\[
 |Q_j(n)F_i(n)-U_{j,i}(n)|\le X^{-H-1}\exp(O_B(H\log H)).
\]
先取 \(\delta\) 足够小以使右侧至多 \(X^{-H/2}\)，再取 \(c<1/2\)，用代入秩和整数下界即证。
