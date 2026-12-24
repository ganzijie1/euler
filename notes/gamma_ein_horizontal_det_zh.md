# 单条方向行列式的实渐近

令 \(T_n(c)\) 为[单条方向矩阵](gamma_ein_horizontal_single_zh.md)，\(U_n\) 为同样下标的 \(1/(k-j)!\) 矩阵。对固定实数 \(c<\log2\)，有
\[
 \log\frac{\det T_n(c)}{\det U_n}
 = n\log\log n+\frac{n}{\log n}(\log4-1+\gamma-c)
 +O_c(n/\log^2n).
\]
其中 \(\det U_n=\prod_{i=0}^{n-1}i!/(n+i)!\)，由下降阶乘的 Vandermonde 行列式直接得到。

沿用前文的插值共轭，两行列式之比等于 \(\det(D-K)\)，其中 \(D_i=H_{n+i}-H_i+H_{n-1-i}-c\) 为正对角元，反对称矩阵 K 的非对角元为 \(1/(i-j)\)。由反对称矩阵的共轭纯虚特征值配对，
\[
 0\le\log\det(D-K)-\sum_i\log D_i
 \le\tfrac12\sum_{i\ne j}\frac{1}{D_iD_j(i-j)^2}
 \ll \sum_i D_i^{-2}.
\]
当 \(n-i\ge\sqrt n\) 时 \(D_i\gg\log n\)，其余下标有 \(D_i\ge\log2-c\)。所以右边为 \(O_c(n/\log^2n)\)。

令 \(L=\log n\)。由调和数估计
\[
 |D_i-L|\ll_c 1+\log(n/(i+1))+\log(n/(n-i)),
\]
故偏差平方和为 \(O_c(n)\)。除去最后 \(O(\sqrt n)\) 项，\(\log D_i\) 在 L 展开至一次的误差为 \(O_c((D_i-L)^2/L^2)\)，尾端总影响为 \(O_c(\sqrt n\log L)\)。线性项用精确恒等式
\[
 \sum_i D_i=2nH_{2n}-nH_n-n-nc
\]
即得主张。

所以当 \(c=\gamma\) 时，第一修正项仍为正量 \((\log4-1)n/\log n\)。在此矩阵中，快衰减条件未带来额外的小行列式。
