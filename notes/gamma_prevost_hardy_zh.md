# 割平面矩的最佳指数与分母增长

令 \(F(z)=\int_0^\infty \rho(t)/(t+z)\,dt\)，实密度满足 \(|\rho(t)|\le1/(\pi^2+\log^2t)\)。若 \((1-x)F(x)\) 的前 \(n\) 个矩（从零次起）消失，则
\[
 \left|\int_0^1 x^n(1-x)F(x)dx\right|
 \le 16^{-n}\exp(O(\sqrt n\log n)).
\]
同一估计适用于去掉 \(1-x\) 的情形。由[三角构造](gamma_prevost_cubic_zh.md)，去掉 \(1-x\) 时 \(16^{-n}\) 的指数不能再改善。以下用半平面核的矩行列式证明上界。

## 函数空间

取右半平面上核 \(1/(s+\bar t)\) 的 Hilbert 空间。等价地，把单位圆盘上 Taylor 系数平方和有限的函数 \(h\) 送到
\[
 \frac{\sqrt2}{1+s}h\left(\frac{s-1}{s+1}\right)
\]
并保持范数。几何级数直接给出该核。乘以有界全纯函数时算子范数不超过其上确界，由圆周平方平均得到。

记 \(G(z)=(1-z)F(z)\)，也允许 \(G=F\)。则
\[
 \|G(s^2)/(1+s)^3\|\ll1 .
\]
确实 \(|\operatorname{Im}F(z)|\le\pi\sup|\rho|\) 由 Poisson 核积分得到，且 \(|F(1)|\le1\)。在圆盘坐标下，虚部的圆周平方平均控制所有正次 Taylor 系数平方和的一半。于是 \(F(s^2)/(1+s)\) 范数有界，再乘以 \((1-s^2)/(1+s)^2\) 或 \(1/(1+s)^2\) 即可。

## 行列式上界

对 \(1\le w(s)\le C\) 于 \([0,1]\)，定义
\[
 T_j(f)=\int_0^1 x^j w(\sqrt x) f(\sqrt x)\,dx .
\]
因评价范数为 \(1/\sqrt{2s}\)，这些泛函连续。令 \(D_m\) 为 \(T_0,\dots,T_{m-1}\) 的 Gram 行列式。展开行列式并分别对两组积分变量反对称化，得
\[
 D_m=\frac1{(m!)^2}\int_{[0,1]^{2m}}
 \Delta(s^2)\Delta(t^2)
 \det\left(\frac1{s_i+t_j}\right)
 \prod_i4s_it_i w(s_i)w(t_i)\,ds\,dt ,
\]
其中 \(\Delta(s)=\prod_{i<j}(s_j-s_i)\)。由 Cauchy 行列式公式，前三个因子的积等于
\[
 \Delta(s)^2\Delta(t)^2
 \frac{\prod_{i<j}(s_i+s_j)(t_i+t_j)}{\prod_{i,j}(s_i+t_j)} .
\]
分式不超过 \(\prod_i(4s_it_i)^{-1/2}\)。因有符号测度 \(\nu=\sum_i(\delta_{s_i}-\delta_{t_i})\) 总质量为零，
\[
 \iint\log(u+v)\,d\nu(u)d\nu(v)
 =-\int_0^\infty\left(\int e^{-yu}d\nu(u)\right)^2dy/y\le0.
\]
去掉两组对角项即得所需上界。零端点为零测集。

所以 \(D_m\le C_1^m(\int\Delta(s)^2 ds/m!)^2\)。括号内为 \([0,1]\) 上普通矩行列式，等于各次首一正交多项式的平方范数之积。用首一平移 Chebyshev 多项式作上界，得
\[
 \sqrt{D_m}\le \exp(O(m))16^{-m(m-1)/2}.
\]
## 从整组体积提取单个矩

令 \(d_j\) 是 \(T_j\) 在前 \(j\) 个泛函的公共核上的范数，于是 \(\prod_{j<m}d_j=\sqrt{D_m}\)。有一致下界 \(d_j\gg16^{-j}\)。事实上用[三重分母构造](gamma_prevost_cubic_zh.md)的正交法，权乘以 \(w(\sqrt x)\) 后同样适用。所得试验函数为
\[
 f(s)=\frac{s}{(1+s)^4}\prod_{i=1}^j\frac{s-a_i}{s+a_i}
\]
且范数有一致上界。因 \(w\ge1\)，Jensen 下界仍适用。

现在取 \(k=\lfloor\sqrt n\rfloor,\ R=n,\ w(s)=(1+s/R)^{2k}(1+s)^3\)，在所需区间上有一致上下界。对 \(0\le i<k\) 取
\[
 f_i(s)=\frac{s^{2i}G(s^2)}{(1+s/R)^{2k}(1+s)^3}.
\]
其范数为 \(O(R^{2i})\)，由 \(|s/(1+s/R)|\le R\) 得到。若 \(M=\int_0^1x^nG(x)dx\)，则 \(T_j(f_i)=0\) 对 \(j<n-i\) 成立，且 \(T_{n-i}(f_i)=M\)。因此
\[
 |M|^k\le \exp(O(k^2\log n))\prod_{j=n-k+1}^n d_j
 \le \exp(O(k^2\log n+n))16^{-\sum_{j=n-k+1}^n j}.
\]
第二步对全体使用行列式上界，对初段使用逐项下界。开 \(k\) 次方即证。

## 临界指数

若两组数列的误差 \(\gamma+s-H'_j+\log(j+1)\) 都来自由固定倍数的原密度控制的 Stieltjes 核，且 \(D_j H'_j\) 为整数，则在 \(\limsup j^{-1}\log D_j<\log16\) 时，足够长的相同初段决定整个数列及常数。若首个不同项为 \(j\)，取两核之差，乘 \(1-x\) 后前 \(j-1\) 个矩消失，第 \(j-1\) 次矩绝对值至少 \(1/D_j\)，与上界矛盾。数列完全相同后由矩趋于零可得常数相同。

若 \(\liminf j^{-1}\log D_j>\log16\)，且 \(D_j\) 为 \(L_j\) 的倍数，则[三重分母构造](gamma_prevost_cubic_zh.md)中的取整步长改用 \(1/D_j\)，可实现任意充分小的常数变形。两种结论没有覆盖等号，也没有把积分表示的假设削弱为仅知道逐列误差界。


