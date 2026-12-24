# 代数次数判据提高到接近线性

设 \(a,C>0\)，无穷多个 N 上有 \(Z=Z_N>0,\ d=d_N\ge1\) 使
\[
 Z^d\in\mathbb Q,\quad h(Z)\le C\log N,\qquad
 |\log Z+\gamma|\le \exp(-(a-o(1))N\log N).
\]
若 \(\gamma\in\mathbb Q\)，则
\[
 \boxed{\liminf \frac{d\log N}{N\log\log N}\ge\frac a{4C}.}
\]
故在上述精度和高度下，若能使左边严格小于右边，即得欧拉常数无理。这改进了[单指数积分判据](gamma_dwork_logisticradical_zh.md)。证明对任意固定非零有理目标同样成立。

## 多指数辅助式

反设 \(\gamma=u/v\)，其中 u,v 为固定正整数。取 \(z=-ud/v,\ R=Z^d\)，以及
\[
 m=\lfloor aN/2\rfloor,\qquad k=\left\lfloor 2\log N/\log\log N\right\rfloor,\qquad H=(k+1)m .
\]
若结论不成立，取子列使 \(d\le cN\log\log N/\log N,\ 4Cc<a\)。对 \(i=0,\ldots,k\) 定义
\[
 F_i(x)=\frac1{2\pi i_{\rm im}}\oint
 \frac{e^{xt}\,dt}{(t-i)\prod_{j=0}^k(t-j)^m}
 =\sum_{j=0}^k P_{ij}(x)e^{jx},
\]
其中 \(i_{\rm im}^2=-1\)，围道正向包围全部极点。由留数，\(P_{ii}\) 次数恰为 m，其余次数至多 \(m-1\)。在无穷远展开分母倒数可见 \(F_i\) 的零点阶数恰为 H。因此矩阵 P 的行列式是非零常数乘 \(x^H\)。最高项只来自对角线，而将第零列加上其余列的 \(e^{jx}\) 倍后可见零点阶数至少 H。

## 整数化与高度

置 \(L_k=\operatorname{lcm}(1,\ldots,k)\)，取
\[
 B=m!v^m(k!)^m L_k^{m+1}.
\]
则 \(B P_{ij}(z)\) 都为整数。事实上在 \(t=j+w\) 处，除 \(e^{jx}\) 外展开 \(e^{xw}\)，分母由 \(m!v^m\) 吸收。其余极点的常数项分母来自 \((j!(k-j)!)^m\) 和至多一个额外差值，正次展开至多再引入 m 个差值。乘 B 后的大小满足
\[
 \max_{i,j}|BP_{ij}(z)|\le
 m!v^m L_k^{m+1}\, 2^{km}\,e^{|z|}\,2^{H+m+2}
 \le e^{(a/2+o(1))N\log N}.
\]
这里 \(2^{km}\) 来自 \(\binom kj^m\)，负二项式展开系数的绝对值和由 \((1-w)^{-H-1}\) 在 \(1/2\) 处估计，且 \(\log L_k=O(k)\)。

## 解析估计和矛盾

取围道半径 \(H/|z|\)，它与 k 的比趋向无穷。因此
\[
 \log |BF_i(z)|\le\log B+O(H)-H\log(H/|z|)
 \le m\log m-H\log(m/|z|)+O(H).
\]
因 \(\log(m/|z|)\ge(1-o(1))\log\log N\)，得到
\[
 |BF_i(z)|\le e^{(-a/2+o(1))N\log N}.
\]
而 \(|R-e^z|\le e^{(-a+o(1))N\log N}\)，二者都在 \((0,1)\) 中。代入 \(R^j\) 替代 \(e^{jz}\) 的代价至多 \(k(k+1)\max|BP_{ij}(z)|\,|R-e^z|\)，同样满足上一式的上界。

行列式非零表明至少一个 \(\sum_j BP_{ij}(z)R^j\ne0\)。其分母至多为
\[
 \exp(kd h(Z))\le\exp((2Cc+o(1))N\log N),
\]
与 \(2Cc<a/2\) 矛盾。若取反号的非零有理目标，先取倒数即可。
