# 调和倍增差只需模一收敛即可确定全部相容乘子

令 \(g\in\widehat{\mathbb Z}\)，记 \(x_j=g(1/j)\in\mathbb R/\mathbb Z\)，\(D_n=H_{2n}-H_n\)。则以下四条等价。

1. \(g\) 来自普通整数。
2. \(gD_n\) 在圆群中收敛。
3. \(g(D_n-D_{n-1})\to0\)。
4. \(x_{2n-1}-x_{2n}\to0\)。

由 \(D_n\to\log2\) 和 \(D_n-D_{n-1}=1/(2n-1)-1/(2n)\)，前三个蕴含直接成立。下证第四条推出第一条。[平方根误差条件](gamma_harmonic_half_zh.md)在这里完全去掉。

## 奇素数

下文用 \(s\sim t\) 表示圆群中差趋于零。取 \(n=2u\)，其中 \(u\) 为趋于无穷的奇数。由第四条
\[
 x_{n-1}\sim x_n,\quad x_{n+1}\sim x_{n+2},\quad x_u\sim x_{u+1}.
\]
所以
\[
 2(x_{n-1}-x_{n+1})\sim x_u-x_{u+1}\sim0.
\]
又因 \(n^2\) 为偶数，
\[
 x_{u^2}=4x_{n^2}\sim4x_{n^2-1}=2(x_{n-1}-x_{n+1})\sim0.
\]
取 \(A_u\) 为 \(g\bmod u^2\) 的最小绝对值代表元，则 \(A_u=o(u^2)\)。于是 \(A_{3u}-A_u\) 被 \(u^2\) 整除且为 \(o(u^2)\)，最终为零。对任意充分大的奇数 \(u,v\)，
\(A_u-A_v=A_{3^ju}-A_{3^jv}\) 被 \(9^j\) 整除。故 \(A_u\) 最终恒等于某整数 \(a\)。所有奇素数分量均为 \(a\)。

## 二进分量

任意趋于无穷的偶数 \(m\) 满足 \(x_m\sim x_{m-1}=a/(m-1)\to0\)，奇数下标显然也满足 \(x_m\to0\)。取 \(B_m\) 为 \(g\bmod m\) 的最小绝对值代表元，则 \(B_m=o(m)\)。由 \(m\mid B_{2m}-B_m\) 知 \(B_{2m}=B_m\) 最终成立。沿两条倍增链比较得 \(B_m\) 最终恒定，公共值必为 \(a\)。故 \(g=a\)。

## 欧拉常数

对 \(C_{n,m}=H_n+H_m-H_{nm}\)，有
\[
 g C_{n,m}\longrightarrow\beta \quad(\min(n,m)\to\infty)
 \quad\Longleftrightarrow\quad
 \exists a\in\mathbb Z:\quad g=a,\quad \beta=a\gamma\bmod1 .
\]
正向由 \(C_{2n,m}-C_{n,2m}=D_n-D_m\) 得 \(gD_n\) 为柯西列，反向用调和渐近展开。

特别地，若 \(\zeta_{n,m}=\exp(2\pi i C_{n,m})\)，则在全部相容的分圆域自同构中，恰有恒等和复共轭使 \(\zeta_{n,m}\) 的像在双下标趋于无穷时收敛。两极限为 \(\exp(\pm2\pi i\gamma)\)。证明它们不是单位根仍等价于原问题。

## 一致正下界

记 \(d_j=1/(2j-1)-1/(2j)\)。对每个奇数 \(u\) 有有理恒等式
\[
 \frac1{u^2}=-4d_{2u^2}+2d_u-2d_{u+1}+d_{(u+1)/2}.
\]
若 \(\limsup_j\|gd_j\|<1/90\)，则 \(\limsup_{u\ {\rm odd}}\|x_{u^2}\|<1/10\)。因此 \(|A_{3u}-A_u|<u^2\) 最终成立，奇素数分量相同。接着对偶数 \(m\) 利用 \(x_{m-1}\to0\)，得 \(\limsup_m\|x_m\|<1/90\)，故 \(|B_{2m}-B_m|<m\) 最终成立。由此每个非普通整数乘子都满足
\[
 \limsup_n\|g d_n\|\ge1/90,\qquad
 \limsup_{\min(m,n)\to\infty}\|g C_{n,m}-\beta\|\ge1/360
\]
对任意 \(\beta\) 成立。第二式来自
\(d_n=(C_{2n,m}-C_{n,2m})-(C_{2(n-1),m}-C_{n-1,2m})\)，这里 \(n\ge2\)。
