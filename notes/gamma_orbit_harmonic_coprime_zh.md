# 互素辅助多项式与任意小于一次的指数

令 \(F(m)=2h_0(m)-h_0(m^2)=\gamma-D_m\)，记号见[平方下标](gamma_orbit_harmonic_square_zh.md)。对任意固定 \(0<\delta<1\)，置 \(H=\lfloor X^\delta\rfloor\)。存在 \(c,C>0\)，在 \([X,2X]\) 中除去至多 \(O_\delta(H)\) 个整数后，有
\[
 |F(m)-u/v|\ge X^{-CH}
 \quad (1\le v\le X^{cH},\ u\in\mathbb Z).
\]

## 高次短解

给定固定的 \(0<\lambda,\epsilon<1\)，取 \(N=\lfloor\lambda H\rfloor\)。选择足够大的固定整数 \(d\)。可以构造非零整系数多项式 \(A(T,Y)\)，两次数至多 \(N,d\)，对数高度至多 \(\epsilon H\log H\)，满足
\[
 \operatorname{ord}_{1/T}A(T,\widehat F)\ge H.
\]
确实，取系数在 \(0,\ldots,\lfloor H^{\epsilon H}\rfloor\) 中。记录从 \(T^N\) 到 \(T^{1-H}\) 的系数，清分母可用 \(\operatorname{lcm}(1,\ldots,N+H+2)^{2d}\)。由卷积中各阶乘之积不超过总阶乘，每一项记录的取值数至多为 \(H^{\epsilon H+N+H}e^{O_d(H)}\)。因此只需
\[
 (d+1)\lambda\epsilon>(1+\lambda)(1+\lambda+\epsilon).
\]
两组同像系数取差即得。

## 两次选择

先选 \(0<\eta<1/4\) 使
\[
 (1-\eta)(1-\delta)>4\eta\delta .
\]
第一次用 \(\epsilon=\lambda=\eta\) 得 \(A_1\)，其 \(Y\) 次数上限记为 \(d_1\)。第二次用 \(\epsilon=\eta,\ \lambda=\eta/(2d_1)\) 得 \(A_2\)，上限 \(d_2\)。在整数多项式环分解 \(A_2\)，将所有与 \(A_1\) 共有的正 \(Y\) 次数不可约因子连同全部重数删去，得 \(B_2\)。置 \(B_1=A_1\)。

每个删掉的因子 \(U\) 的 \(Y\) 次数至多 \(d_1\)，由[形式消失阶界](gamma_orbit_harmonic_square_zh.md)知其代入后消失阶至多
\[
 d_1\deg_T U+O_{d_1}(\log(H+2)).
\]
因子总数至多 \(d_2\)，故总损失至多 \(\eta H/2+O_{d_1,d_2}(\log(H+2))\)。因此两者的消失阶都至少为 \(J=\lfloor(1-\eta)H\rfloor\)，两者在 \(\mathbb Q(T)[Y]\) 互素。均有正 \(Y\) 次数，因为非零的纯 \(T\) 多项式不可能具有正消失阶。

所得因子对数高度仍至多 \(\eta H\log H+O_{d_1,d_2}(H)\)。例如令 \(Y=T^{N+1}\)，这里 \(N\) 取第二次构造的次数上限。所有因子代换后各单项式互不混合，所得单变量多项式次数 \(O_{d_2}(H)\)。利用整系数多项式的 Mahler 测度至少为 1、乘法性及系数受 \(2^{\deg}\) 倍测度控制即得，也可直接用单变量因子高度界。

## 实数与整数的比较

对每个 \(B_i\)，用有限 Binet 展开替换 \(F(m)\) 至 \(N_i+J\) 次，\(N_i=\deg_T B_i\)。保留的系数满足 \(|[T^{-j}]\widehat F|\le e^{O(j)}j!\)。由于 \(H=o(X)\)，从第 \(N_i+J\) 项以后所需的有限卷积尾项可用首阶的阶乘界乘 \(e^{O_d(H)}\) 控制，实函数截断误差由 Binet 余项同样控制。具体地，\(T^lY^a\) 只需估计下标 \(j\ge l+J\) 的项，卷积次数至多 \(d_i(N_i+J)\)，且 \(j!/m^j\) 在该范围递减。故
\[
 |B_i(m,F(m))|\le X^{-J}H^{\eta H+N_i+J}e^{O_\delta(H)}
 \le X^{-c_0H}
\]
对某个 \(c_0>0\) 成立。两多项式对第二变量的导数在 \(|Y|\le2\) 上至多 \(X^{O_\delta(H)}\)。

两者的 \(Y\) 结式是非零多项式，次数至多 \(d_1N_2+d_2N_1=O_\delta(H)\)。除去其整数根，至少一个 \(B_i(m,u/v)\ne0\)，绝对值至少为 \(v^{-d_i}\)。取 \(c<c_0/(2\max(d_1,d_2))\)，再用中值定理得证。远离 \([-2,2]\) 的有理数直接满足结论。

若 \(\gamma\) 是有理数，\(F(m)\) 的对数分母仍为 \((1+o(1))m^2\)。这个估计没有跨越该差距。
