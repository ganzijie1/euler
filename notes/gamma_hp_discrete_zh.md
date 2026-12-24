# 整数支撑的矩约束与两个参数的精度

沿用[矩泛函](gamma_hp_positive_pair_zh.md)的记号。令 \(D_d\) 为矩形 \([2,3]\times[0,1]\) 内满足
\[
 L_{t,g}(P)\ge0\quad\text{对所有次数至多 }d\text{ 且在整数 }n\ge3\text{ 上非负的整系数多项式 }P
\]
的点集。也可用实系数，因为先加 \(\epsilon(1+x)^d\) 后逐项用误差小于 \(\epsilon/2\) 的有理系数逼近，清分母再取极限即可。

以下给出研究推导。记 \(Q(r)\) 为以 \((e,\gamma)\) 为中心、半边长为 \(r\) 的闭正方形。存在 \(C_0>c_0>0\)，对充分大的 \(d\) 有
\[
 Q(\exp(-C_0\log^2 d))\subset D_d\subset Q(\exp(-c_0\log^2 d)).
\]
这里用到了整数之间的间隙。仅要求在整个实半轴非负的多项式给出的约束更弱。

## 递推恒等式

写 \(T_t=2C-tB\)，令
\[
 (RP)(x)=xP(x)-(2x+2)P(x+1)+(x+1)P(x+2).
\]
有精确公式
\[
 T_t(RP)=\frac te\sum_{n\ge0}\frac{(2-n)P(n)}{n!}-2P(0).
\]
为核对，取 \(h=z-1\)，形式级数 \(F=T_t(z^x)=\sum_{k\ge0} k!(2S_k-tS_k^2)h^k\)，其中 \(S_k=\sum_{j=0}^k(-1)^j/j!\)。直接代入 \(S_k-S_{k-1}=(-1)^k/k!\) 得
\[
 h^2 F'-(1-h)F=(t(1-h)e^h-2)/(1+h).
\]
乘以 \(z\) 后左端是 \(T_t(R(z^x))\)，比较 \(h\) 的系数即可。只需形式级数运算。

也可以直接写 \(R=-I+(x+1)\Delta^2\)，\(\Delta P(x)=P(x+1)-P(x)\)。令 \(f_k=(x)_{\underline k}\)，则
\[
 Rf_k=-f_k+k(k-1)(f_{k-1}+(k-1)f_{k-2})
\]
（负下标视为零）。代入 \(d_k=kd_{k-1}+(-1)^k\) 得 \(C(Rf_k)=-[k=0]\) 及 \(B(Rf_k)=k-1\)。这与上式一致，因为 Poisson 均值为 1 时下降阶乘矩均为 1。[整数核对](verify_gamma_hp_discrete.py)覆盖 \(0\le k\le1000\)。

## 控制所有整数下标

取固定小数 \(b>0\)，令 \(E_d(x)=\sum_{j=0}^d b^{2j}x^j/(2j)!\)。由[指数矩比较](gamma_hp_positive_pair_zh.md)可选 \(b\) 使整个矩形上 \(|L_{t,g}(E_d)|=O(1)\)。取 \(a=b/10\)。对任意充分大的 \(m\le\sqrt d\)，可构造实多项式 \(P_m\)，次数至多 \(m\)，满足 \(P_m(0)=1\)，且对所有整数 \(n\ge1\)，
\[
 (1+n)\max_{j=0,1,2}|P_m(n+j)|\le \delta_m E_d(n),\qquad
 \delta_m=\exp(-c_1\log^2 m).
\]

具体地，将[平方矩逼近](gamma_hp_moment_min_zh.md)中的余弦改成
\(\cos((2a/\pi)\operatorname{arctanh}(z)\sqrt x)\)，截断至 \(2m\) 次。取 \(r=a\log m/(2\pi)\)，\(K=\lfloor(r/(\pi+1))^2\rfloor\)，用该文 \(W\) 对应的概率分布平均，代入 \(z=\tanh(\pi y/(2a))\)，其中 \(|y|\le r\)。各系数由 Cauchy 估计至多 \(e^{a\sqrt x/2}\)。故在全部 \(x\ge0\) 上
\[
 |P_m(x)-W(\sqrt x)|\ll e^{-c_2\sqrt m}e^{a\sqrt x/2}.
\]
对正整数 \(x\)，有 \(|W(\sqrt x)|\le\rho^K\)，其中 \(\rho<1\)。当 \(0\le n\le X=(d/b)^2\) 时，\(E_d(n)\gg e^{b\sqrt n}\)，因为参数不超过 \(d\) 的 Poisson 分布在 \(2d\) 以上的尾概率指数小。于是得到所需估计的第一段。

对 \(n\ge X\)，由区间 \([0,X]\) 上的上界及 Chebyshev 外推，
\[
 |P_m(n+j)|\ll e^{d/20}(4(n+2)/X)^m,\qquad
 E_d(n)\ge \frac{d^{2d}}{(2d)!}(n/X)^d.
\]
后式的首因子为 \(\exp((2-2\log2)d+O(\log d))\)。由 \(m\le\sqrt d\) 得第二段。
## 外界

对 \(D_d\) 中的点，将 \(L_{t,g}\) 作用于 \(O(\delta_m)E_d\pm P_m\) 以及 \(O(\delta_m)E_d\pm RP_m\)，这里各隐含常数选取固定且充分大。由非负性，
\[
 |L_{t,g}(P_m)|+|L_{t,g}(RP_m)|\ll\delta_m .
\]
因为 \(RP_m(0)=-2P_m(1)+P_m(2)\)，去掉前三个原子的修正仍有 \(T_t(RP_m)=O(\delta_m)\)。递推公式右边的和等于 \(2+O(\delta_m)\)，由 \(\sum E_d(n)/n!\ll1\) 可见。取 \(m=\lfloor\sqrt d\rfloor\) 得
\[
 |t-e|\ll\exp(-c_3\log^2 d).
\]

还需 \(|B(P_m)|\le\exp(O(\log^2 m))\)。由[泛函分解](gamma_hp_positive_pair_zh.md)，\(eB=2e^{-1}\mathbb E_N+2J-T_e\)。前后两项由实轴上的误差界及指数矩有界。对中间项，由 \(|J(x^k)|\le H^{k+1}k!\)，
\[
 J_*(u)=\sum_{k\ge0}\frac{(-1)^ku^{2k}J(x^k)}{(2k)!}
\]
为增长至多 \(H\exp(H|u|^2)\) 的整函数。对 \(J_*((2a/\pi)\operatorname{arctanh}z)\) 在半径 \(1-1/m\) 上用 Cauchy 估计，前 \(2m+1\) 个系数均至多 \(\exp(O(\log^2 m))\)。这些系数正是将 \(J\) 作用于构造 \(P_m\) 时的相应多项式系数所得。求和并平均即得。

现在另取 \(m=\lfloor d^\eta\rfloor\)，\(\eta\in(0,1/2)\) 固定且充分小。两组参数的差给出
\[
 (g-\gamma)(1+O(\delta_m))=(t-e)B(P_m)+O(\delta_m).
\]
使 \(B(P_m)\) 上界中 \(\log^2 d\) 的系数小于 \(c_3/2\)，即得外界。

## 内界

令 \(P\) 为任一可用多项式，\(M=\sum_{n\ge3}a_nP(n)\)。采用[反向估计](gamma_hp_moment_min_zh.md)的 \(d+1\) 个整数节点 \(n_i\)，置 \(L=\log(2ed)\)。该文权重估计给出
\[
 \max_j|\ell_j(0)|/a_{n_j}\le\exp(O(L^2)),
\]
其中 \(\ell_j(x)\) 为 Lagrange 基多项式，节点参数 \(B\) 取大于 \(4/c_0'\)，\(c_0'\) 为该文权重衰减常数。因 \(P(n_j)\ge0\)，对 \(u=0,1,2\) 有 \(|P(u)|\le M\exp(O(L^2))\)。

还可估计 \(|J(P)|\)。由于 \(n_i\ge(i/(B' L))^2\ (B'=B+\sqrt A+1)\)，对 \(v\ge0\) 有
\[
 \prod_i(1+v/n_i)\le \prod_{i\ge1}(1+(B')^2L^2v/i^2)\le\exp(\pi B'L\sqrt v).
\]
将 \(\ell_j(x)=\ell_j(0)\prod_{i\ne j}(1-x/n_i)\) 逐项估计，利用 \(k!=\int_0^\infty e^{-s}s^k ds\) 得
\[
 |J(\ell_j)|\le H|\ell_j(0)|\int_0^\infty e^{-s+\pi B'L\sqrt{Hs}}ds
 \le|\ell_j(0)|\exp(O(L^2)).
\]
插值即得 \(|J(P)|\le M\exp(O(L^2))\)。

最后，混合 Poisson 变量先积分掉其中一个指数变量便有
\[
 \Pr(N=n)=\int_0^\infty e^{-u}\frac{u^n}{(1+u)^{n+1}}du
 \le e\int_0^\infty e^{-v-n/v}\frac{dv}{v}
 \ll n^{-1/4}e^{-2\sqrt n}\quad(n\ge1).
\]
最后一步令 \(v=\sqrt n e^s\)，用 \(2\cosh s\ge2+s^2\)。故 \(n\ge3\) 时 \(\Pr(N=n)\ll a_n\)。由泛函分解可知 \(|B(P)|\le M\exp(O(L^2))\)。于是两个参数同时各扰动至多 \(\exp(-C_0\log^2 d)\) 时，泛函变化不超过 \(M/2\)，得证。

这给出有限次数下的双边精度。中心附近保留的正方形仍含有理点，尚无排除任一固定有理第二坐标的算术估计。
