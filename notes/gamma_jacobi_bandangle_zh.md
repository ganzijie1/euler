# 分段加权下的指数角度估计

固定 \(h\ge1\)。在[第二极小值的极限公式](gamma_jacobi_bandlimit_zh.md)中，存在常数 \(\eta,c>0\)，可把原坐标 \(x_j=w_j/\binom Nj\) 改为
\[
 x_j=\frac{w_j}{\binom Nj r_j},\qquad
 r_j=\begin{cases}1&j\le \eta N,\\2^{-\lfloor cN\rfloor}&j>\eta N.\end{cases}
\]
按此坐标的最小实原像范数记二维 Gram 矩阵为 \(G\)。以下量完全由有理数计算其值或平方：
\[
 \alpha=-G_{12}/G_{22},\qquad \rho=\sqrt{\det G}/G_{22},\qquad
 \nu_N(S,A)^2/G_{22}=(A-\alpha S)^2+\rho^2S^2.
\]
则对某个 \(\kappa>0\) 有
\[
 0<\rho\le e^{-\kappa N},\qquad
 |\alpha-\gamma|\le e^{-\kappa N}\rho .
\]

## 证明

在原坐标下，前文的对数修正与质量修正每单位成本至多 \(e^{-bN}\)，其中单位指对数向量的一范数加质量绝对值，且修正列在 \(j\ge bN\) 内。这里取 \(b>0\) 充分小。取 \(c\log2<b/4\)，新坐标下成本至多 \(e^{-3bN/4}\)。对每个 \(j\le\eta N\) 的坐标单位向量，其原多项式系数绝对值和至多
\[
 \binom Nj 2^j\binom{N+j}j\le e^{O(\eta\log(1/\eta))N}.
\]
对数向量一范数另乘 \(O(\log N)\) 即可。选 \(\eta<b\) 充分小，便可用高阶坐标中范数至多 \(e^{-bN/2}\) 的向量，把每个低阶坐标单位向量补成质量和对数全零的向量。

令 \(u\) 为质量一、对数零的最小范数实原像归一化后的单位向量。它垂直于上述每个补成的向量，故低阶坐标绝对值均至多 \(e^{-bN/2}\)。新误差向量为 \((r_j e_{N,j})\)，高阶部分的范数至多 \(2^{-\lfloor cN\rfloor}/(N+1)\)。于是 \(u\) 的误差指数小。又由前文的有限坐标修正论证，\(\sqrt{G_{22}}\sim N/C_h\)。未归一化的最小原像输出是 \((1,\alpha)\)，范数为 \(\rho\sqrt{G_{22}}\)，至多为质量修正的成本。合并以上估计得到两式。

## 有理假设时的精确误差

令 \(R_N=\lambda_2(N)/\sqrt{G_{22}}\)，极小值在 \(\mathbb Z^2\) 上取。若 \(\gamma=a/b\) 既约，设 \(\epsilon=(\alpha-\gamma)/\rho\)。写 \(s=\rho S\) 及 \(d=A-\gamma S\)，则
\[
 (d-\epsilon s)^2+s^2
 =(1+\epsilon^2)\left(s-\frac{\epsilon d}{1+\epsilon^2}\right)^2+
 \frac{d^2}{1+\epsilon^2}.
\]
非平行于 \((b,a)\) 的行满足 \(|d|\ge1/b\)。在 \(d=1/b\) 的行中 \(s\) 构成步长 \(b\rho\) 的等差数列，故充分大的 \(N\) 有
\[
 0\le R_N^2-\frac1{b^2(1+\epsilon^2)}
 \le \tfrac14 b^2\rho^2(1+\epsilon^2).
\]
此时 \((b,a)\) 自身的归一化长度已经趋零。特别地 \(R_N\) 在有理假设下以指数速度趋于 \(1/b\)。若 \(\gamma\) 无理，仍可用两条固定的相邻逼近证明 \(R_N\to0\)。仅有指数角度估计不能判定 \(\gamma\) 属于哪一种情形。

[有限检验](verify_gamma_jacobi_bandangle.py)验证了 820 个升阶与范数等式。另取 \(h=1,\eta=1/16,c=1/24\) 计算六个有限尺度，\(N=256\) 时 \((\alpha-\gamma)/\rho\) 约为 \(-2.34\cdot10^{-20}\)，\(R_N\) 约为 \(6.76\cdot10^{-37}\)。这两个实验参数未证明适用于上面的渐近结论。
