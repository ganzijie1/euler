# 欧拉常数求积的最小整数权重

设 \(F(x)=\psi(1+x)+\gamma\)，则 \(F(0)=0\)，由 \(\Gamma(1)=\Gamma(2)=1\) 得 \(\int_0^1 F=\gamma\)。记
\[
 L_m f(x)=m^{-1}\sum_{j=0}^{m-1}f((x+j)/m),\qquad
 R_m(x)=\sum_{j=1}^{m-1}(1/j-1/(x+j)).
\]
由乘法公式，\((1-L_m)F-R_m\) 为常数。

给定整数 \(s,a\)，取素数 \(m\le\lceil\sqrt{5d}\rceil\)，在 \([0,1]\) 分母至多 \(d^A\) 的有理点上取整数权重 \(\lambda_m\)，各自总和为零。要求
\[
 T=s\delta_0+\sum_m\lambda_m(1-L_m),\qquad
 T(P)=s\int_0^1P\quad(\deg P\le d),\qquad T(F)=a .
\]
记 \(H_d(s,a)\) 为 \(|s|+\sum_m\|\lambda_m\|_1\) 的最小值。存在绝对常数 \(A,C\)，对充分大的 \(d\) 一致有
\[
 C^{-1}U\le H_d(s,a)\le C U+
 \exp(Cd\log\log d/\log d),\qquad
 U=|s|+\rho^d|a-s\gamma|,\quad \rho=3+\sqrt8 .
\]

## 下界

在 \(t=2x-1\) 坐标下，\(F(x)+1/(1+x)\) 到下一个极点 \(t=-5\) 之前解析，任取参数介于 \(\rho\) 与 \(5+\sqrt{24}\) 之间的 Bernstein 椭圆，截断 Chebyshev 展开给出 \(O(\rho^{-d})\) 的一致误差。对 \(1/(1+x)=2/(3+t)\) 本身，写 \(t=\cos\theta\)，由几何级数有
\[
 \frac2{3+t}=\frac2{\sqrt8}\left(1+2\sum_{k\ge1}(-1/\rho)^k\cos(k\theta)\right).
\]
所以整个 \(F\) 也有同阶逼近。用 \(T-s\int\) 作用，其范数至多为所计代价的两倍，得到下界。

## 先实现多项式矩

由 Bertrand 定理选允许范围内 \(m\asymp\sqrt d\) 的素数。在次数至多 \(d\) 的多项式上令
\[
 \lambda(P)=s\sum_{h\ge0}\left(\int_0^1P-L_{m^h}P(0)\right).
\]
左端点和的误差至多为 \(\min(2,2d^2/m^h)\|P\|_\infty\)，用到了 Markov 不等式。故范数为 \(O(|s|)\)，且 \(\lambda(1)=0\)。由积分不变性和望远镜求和，
\(\lambda((1-L_m)P)=s(\int P-P(0))\)。

取 \(N=8(d+1)^2\)。在 \(j/N\) 上的最大绝对值控制全区间范数，因最近点距离至多 \(1/(2N)\)，Markov 不等式给出控制常数至多 2。由有限维 Hahn–Banach 延拓可取该网格上的实权重实现 \(\lambda\)，总变差 \(O(|s|)\)。其输出 \(a_0=\lambda(R_m)\) 由下界证明满足 \(|a_0-s\gamma|\ll |s|\rho^{-d}\)。

## 以最小量级修正输出

在同一网格上，\(R_2\) 到次数至多 \(d\) 的多项式空间的最大范数距离至少为 \(c\rho^{-d}\)。确实，若网格误差为 \(\epsilon\)，则
\[
 Q(x)=x-(1+x)P(x),\qquad Q(-1)=-1
\]
次数至多 \(d+1\)，网格范数至多 \(2\epsilon\)，区间范数至多 \(4\epsilon\)。由 Chebyshev 外推不等式 \(1\le4\epsilon|T_{d+1}(-3)|\le4\epsilon\rho^{d+1}\)，其中 \(T_j\) 为第一类 Chebyshev 多项式。

由距离的对偶表示，有网格实权重 \(\mu\) 消去次数至多 \(d\) 的多项式，满足 \(\mu(R_2)=1,\ \|\mu\|_1\ll\rho^d\)。在下标 2 加入 \((a-a_0)\mu\) 即实现全部约束，总代价 \(O(U)\)。

最后应用[整数特解](gamma_quadrature_surjection_zh.md)及[整数化的次指数界](gamma_quadrature_round_zh.md)。所有辅助网格分母均有统一多项式上界，取固定的充分大 \(A\) 即可。Fejér 估计给出的对数代价为 \(O(d\log\log d/\log d)\)，包含了清分母与最后的取整。证毕。

## 有理性问题的等价形式

对任意固定的整数对 \(s\ne0,a\)，若 \(s\gamma=a\)，则 \(H_d^{1/d}\to1\)，否则 \(H_d^{1/d}\to\rho\)。因此对每一对这样的整数只需证明沿某一子列权重有指数下界，即可证明无理性。上面的下界含未知的 \(|a-s\gamma|\)，自身无法完成这一步。

由 Dirichlet 逼近，取 \(M=\lfloor\rho^{d/2}\rfloor\)，无条件有某对 \(1\le s\le M,\ a\in\mathbb Z\) 使 \(|a-s\gamma|\le1/M\) 且 \(H_d\ll \rho^{d/2}\)。这里没有严格的正下界。
