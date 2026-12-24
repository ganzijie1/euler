# Gompertz 矩阵全部误差的极限分布

沿用 [Hankel 矩阵逼近](gamma_gompertz_hankel_zh.md)的 \(G,A_n,B_n\)。令 \(\lambda_{n,j}\) 为全部广义特征值。设
\[
 z_{n,j}=-\frac{\log(G-\lambda_{n,j})}{\sqrt n}.
\]
则这些数的经验分布收敛到 \([0,8]\) 上的密度
\[
 \frac{\sqrt{64-z^2}}{16\pi}.
\]
尤其是
\[
 \log\frac{\det(GB_n-A_n)}{\det B_n}
 =-\left(\frac{32}{3\pi}+o(1)\right)n^{3/2}.
\]

## 误差计数

记 \(I(x)=I_0(2\sqrt x),\ r(x)=2eK_0(2\sqrt x)/I(x)\)。固定 \(y>0\)。由前篇积分，\(GB_n-A_n-r(y)B_n\) 的二次型对应
\[
 (y-x)e^{-x} h_y(x)\,dx,\qquad
 h_y(x)=I(x)\frac{r(x)-r(y)}{e(y-x)}>0.
\]
在 \(x=y\) 连续延拓。以正权 \(e^{-x}h_y(x)\) 的正交归一基表示这个型，矩阵为 \(y\operatorname{Id}-J_n\)，其中 \(J_n\) 是乘 \(x\) 算子在次数小于 \(n\) 的多项式空间中的压缩。故小于 \(r(y)\) 的误差个数等于 \(J_n\) 大于 \(y\) 的特征值个数。

由 Bessel 方程的 Wronskian 或在零点比较对数主项得
\[
 -r'(x)=\frac{e}{xI(x)^2},\qquad 0\le I'(x)/I(x)\le1/\sqrt x .
\]
第二式由角积分表示得出。差商为 \(-r'\) 在 \(x,y\) 之间的平均。将积分写在 \(u=tx+(1-t)y,\ 0\le t\le1\) 上并求导，利用 \(tx\le u\) 和 \(tx/\sqrt u\le\sqrt x\)，得
\[
 |x(\log h_y)'(x)|\le1+3\sqrt x
\]
对全部 \(y>0\) 一致。

## 递推系数

记正交归一多项式为 \(p_j\)，首项系数为正，递推为
\(xp_j=b_{j+1}p_{j+1}+a_jp_j+b_jp_{j-1}\)，\(b_0=0\)。以下积分均用上述正权。对 \(xp_j^2 e^{-x}h_y(x)\) 的导数积分得
\[
 a_j=2j+1+\int x(\log h_y)'p_j^2=2j+O(\sqrt{j+1}).
\]
估计先得偏差至多 \(1+3\sqrt{a_j}\)，再解二次不等式。边界项为零，因为零点附近权重至多对数增长，无穷远指数衰减。

同理取 \(xp_jp_{j-1}\) 得
\[
 b_j=\frac{\sum_{i=0}^{j-1}a_i}{b_j}+O(\sqrt j).
\]
其中 \(\int xp_j'p_{j-1}\) 由比较 \(xp_j'-jp_j\) 的最高项得到，首一多项式的次首项系数为 \(-\sum_{i<j}a_i\)。误差用 Cauchy 不等式和导数界。故 \(b_j=j+O(\sqrt j)\)，常数均与 \(y\) 无关。

## 极限

对固定非负整数 \(l\)，沿三对角路径展开并求 Riemann 和，
\[
 \frac1n\operatorname{tr}(J_n/n)^l\to
 \int_0^1 t^l dt\,[z^0](2+z+z^{-1})^l
 =\frac1{l+1}\binom{2l}l .
\]
矩阵范数归一化后至多 \(4+O(n^{-1/2})\)，极限矩对应 \((2\pi)^{-1}\sqrt{(4-x)/x}\) 在 \((0,4)\) 上的密度。取 \(y=cn,\ c>0\)，因 \(-\log r(cn)/\sqrt n\to4\sqrt c\)，由计数恒等式得到上述密度的变量代换 \(z=4\sqrt x\)。

全部 \(z_{n,j}\) 一致有界。上端可取 \(y=5n\) 用矩阵范数界。下端只需控制最大误差。在 \(x\ge1/n\) 时 \(r(x)=O(\log(2n))\) 或更小。在 \(x<1/n\) 时，用标准 Laguerre 基和 \(|L_j(x)|\le e^{2\sqrt{jx}}\)，任意次数小于 \(n\) 的多项式满足 \(|P(x)|^2\ll n\int P^2 e^{-x}dx\)。将 \(O(1+|\log x|)\) 在此区间积分即可得到最大误差 \(O(\log(2n))\)。因此可取极限分布的一阶矩，得到行列式公式。
