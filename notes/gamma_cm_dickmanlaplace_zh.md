# 第二位同余与阶乘和

设 \(R(t)=\sum r_i t^i\in\mathbb Q(t)\) 在 0 正则，令
\[
 H(t)=\int_0^t R(u)e^{-u}\,du,\quad
 G=(f e^{-H})^{\langle-1\rangle},\quad A_n=[y^n]G,\quad
 K_p=\sum_{i=0}^{p-1}i!\,r_i .
\]
对所有充分大素数 p 和 \(n=pq+d,\ q\ge1,\ 1\le d<p\)，有
\[
 (pq)!p^q A_n\equiv d^q A_d
 \left(1+pq+\frac{3pq(q-1)}{4d}+pq(K_p+r_0)\right)\pmod{p^2}.
\]
特别地，原第二位同余在该 p 处全部成立等价于 \(K_p+r_0=0\bmod p\)，只需检查 \(n=p+1\)。

## 计算

写 \(H=\sum h_j t^j/j!\)，所有 \(h_j\) 在 p 处整。对 \(0\le j<p\) 有
\[
 h_{p+j}\equiv
 \begin{cases}K_p&j=0,\\-h_j&1\le j<p.\end{cases}
\]
从 \(h_m=\sum_{i<m}r_i(-1)^{m-1-i}(m-1)!/(m-1-i)!\) 直接得到。

用[第二位变换](gamma_cm_dickmanjet_zh.md)，记 \(B=H(g)\)。则
\[
 \mathcal T(B)\equiv B(Y)+pX(K_p-B(Y)).
\]
为验证无限和，考察 \(g^k/k!\) 的某个乘积，因子下标写作 \(p q_i+d_i,\ 0\le d_i<p\)。对目标下标 \(p q+d\)，令 \(s=q-\sum q_i\)。阶乘商与 p 幂提供至少 \(2s\) 个 p，且每个 \(d_i=0\) 的因子再提供至少两个，由[公分母界](gamma_cm_dickmaninverse_zh.md)可得。若有 l 个这样的因子，则 \(ps+d\ge k-l\)。所以 \(k\ge2p\) 时扣掉 \(v_p(k!)\) 后仍至少有两个 p。若 \(p\le k<2p\)，用
\(g^k/k!=\binom{k}p^{-1}(g^p/p!)g^{k-p}/(k-p)!\)。
模 \(p^2\) 变换后 \(g^p/p!\) 仅留下 \(pX\)，与[指数项的单项式展开](gamma_cm_dickmanjet_zh.md)相同。于是高次部分恰为 \(pX\sum_{j<p}h_{p+j}g(Y)^j/j!\)，得到所称公式。

取 \(V=e^B\)，应用[指数变形公式](gamma_cm_dickmanfamily_zh.md)得
\[
 \mathcal T(V)=V(Y)(1+pX(K_p+r_0-B(Y))).
\]
代入 \(nA_n=[y^n](Dg)V^n\)。含 B 的项抵消，常数部分贡献
\(pq d^{q-1}(K_p+r_0)[y^d](Dg)V^d=pq d^q(K_p+r_0)A_d\)，即得结论。

## 实端

若 R 在正实轴无极点，且 \(1-tR(t)>0\) 在其上成立，则
\[
 (\log(f e^{-H}))'=e^{-t}(1/t-R(t)),\qquad
 \lim_{t\to\infty} f(t)e^{-H(t)}
 =\exp\left(-\gamma-\int_0^\infty R(t)e^{-t}dt\right).
\]
这里说的是正实轴上的极限。对于 \(R=P'-P\) 且 P 为在非负实轴无极点的有理函数，实积分等于 \(-P(0)\)。模 p 的阶乘和逐项相消也得到 \(K_p\equiv-P(0)\)。一般有理函数还有简单极点留下的贡献，不能据此把模 p 和直接换成实积分。

[核验脚本](verify_gamma_cm_dickmanlaplace.py) 用四组 R 检查 2324 个系数，包含只在形式级数意义下使用的有理函数。
