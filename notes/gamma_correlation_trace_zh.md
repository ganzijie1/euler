# 二次域取迹给出的统一正下界

沿用[反对称矩阵](gamma_correlation_skew_zh.md)的全阶展开，取 \(x\in\mathbb Q(\sqrt5)\setminus\mathbb Q\)。对每个固定 \(A>0\) 存在 \(c_A>0\)，使充分大的奇数 \(n\) 满足
\[
 \min_{1\le d\le F_n^A}d\|dX_n\|\ge c_A .
\]
这条结论不需子空间定理。它要求所有非常数展开系数都是有理数。

## 构造两个展开

记 \(z=\phi^n\)，\(\sigma(z)=-1/z\)。令 \(f_\infty=x+\sum_{j\ge1}b_j Z^{-j}\)，\(f_0=x^\sigma+\sum_{j\ge1}b_j Z^j\)，有 \(b_j^\sigma=(-1)^j b_j\)。固定 \(t\ge0\)，求次数至多 \(t\) 的 \(P,Q\)，满足
\[
 P-f_\infty Q=O(Z^{-1}),\qquad P-f_0Q=O(Z^t)
\]
分别在无穷远和零处成立。取 \(Q\) 首一且次数 \(t\)，令 \(P\) 为 \(f_\infty Q\) 的多项式部分。零处的前 \(t\) 个方程给出 \(Q\) 的低次系数，其矩阵是 \((x-x^\sigma)I\) 加实反对称矩阵，故可逆。第 \(t\) 项残差非零，否则扩大一阶的同类矩阵有非零核。清除固定分母后可取代数整系数，同时保留 \(\deg Q=t\)。

写 \(P^*(Z)=Z^tP^\sigma(-1/Z)\)，\(Q^*\) 同理。由第二个展开的精确消失阶，\(P^*-f_\infty Q^*\) 在无穷远的常数项非零，正次项都为零。故
\[
 PQ^*-P^*Q=(P-f_\infty Q)Q^*-(P^*-f_\infty Q^*)Q
\]
的次数为 \(t\)，首项非零。于是 \((P(z),Q(z))\) 与其二次共轭对充分大 \(n\) 线性无关。

## 任意分母尺度

给定 \(1\le D\le z^A\)，取 \(t=\lfloor2\log_zD\rfloor\)，则 \(z^t\le D^2<z^{t+1}\)。取单位 \(\lambda=\phi^j\) 使 \(D/z^t\le\lambda<\phi D/z^t\)，允许 \(j<0\)。对 \(\mu=\lambda,\phi\lambda\) 分别取整数对
\[
 (a_\mu,b_\mu)=(\operatorname{Tr}(\mu P(z)),\operatorname{Tr}(\mu Q(z))).
\]
这两对线性无关，因为两嵌入下的系数矩阵行列式为 \(\lambda\sigma(\lambda)(\phi^\sigma-\phi)\ne0\)。由上面两个展开以及 \(|\sigma(\mu)|=1/|\mu|\) 得
\[
 |b_\mu|\ll_A D+z^t/D\ll D,\qquad
 |a_\mu-b_\mu X_n|\ll_A D/z^{t+1}+1/D\ll1/D.
\]
其中第二个共轭向量的残差为 \(O(z^{-t})\)，由星号多项式的常数残差除以 \(z^t\) 得到。所有常数可统一，因为 \(t\) 只有有限种取值。

最后对任意 \(d\le F_n^A\) 取 \(D=Kd\)，在上述构造中先把范围扩大到 \(z^{A+1}\)，再选固定 \(K\) 足够大，使 \(d|a_\mu-b_\mu X_n|\le1/2\)。设 \(a\) 为最近整数，至少有一对的 \(da_\mu-ab_\mu\) 非零。由
\[
 1\le d|a_\mu-b_\mu X_n|+|b_\mu|\|dX_n\|
\]
得证。

例如 \(X_n=\sqrt5+2H_{F_n}-H_{F_n^2}-\gamma\) 满足本结论。若 \(\gamma\) 有理，也可直接取 \(X_n=\sqrt5+2H_{F_n}-H_{F_n^2}\)。后一序列若对某个固定 \(A\) 的乘积最小值在奇数层有下极限零，将推出 \(\gamma\) 无理。

## 前两个区间的精确计算

取 \(x=\sqrt5,\ X_n=\sqrt5+2H_{F_n}-H_{F_n^2}-\gamma\)，有 \(b_1=\sqrt5\)。在 \(t=0\) 用 \(P=\sqrt5,Q=1\)，在 \(t=1\) 用 \(P=\sqrt5(2Z+1),Q=2Z-1\)。以 \(\lambda=\phi^j\) 取迹，分别得到
\[
 (5F_j,L_j),\qquad (5(2F_{n+j}+F_j),2L_{n+j}-L_j).
\]
同一组内下标 \(j,j+1\) 两行的行列式绝对值分别为 10 和 50。

[整数及实球核验](../check_gamma_correlation_trace.py)取 \(5\le n\le201\) 的每个奇数，\(D=\phi^i,\ 0\le i<n\)，共 10197 组。两组行列式均逐项核对，各向量都满足 \(|b|/D<10,\ D|a-bX_n|<50\)。计算中 \(t=0\) 的行列式检验初值误写为 5，由 \(j=0,1\) 时的 \((0,2),(5,1)\) 更正为 10 后全数通过。

## 改用完全有理的观测量

记 \(T_f=2H_f-H_{f^2}\)。对固定 \(A>0\) 取正整数 \(r>A\)，定义
\[
 W_{n,r}=T_{F_n}+\frac{L_{rn}}{F_{rn}}.
\]
若 \(\gamma\) 有理，则对充分大的奇数 \(n\)，
\[
 \min_{d\le F_n^A}d\|dW_{n,r}\|\gg_{A,r,\gamma}1 .
\]
确实，Binet 公式给出
\(|L_{rn}/F_{rn}-\sqrt5|=2\phi^{-rn}/F_{rn}\)，乘以 \(d^2\) 后一致趋于零。故上述取迹结论可直接移用。只要对一组固定的 \(A,r\) 证明左端下极限为零即推出无理性。

当 \(A=1\) 时，\(r=1\) 的近似误差乘以 \(F_n^2\) 后不会趋零。这个限制真实存在。若 \(\gamma=a/b\) 既约，取 \(d=bF_n\)，则 \(dW_{n,1}=bF_n\gamma+b+bL_n-2b/(3F_n)+O_b(F_n^{-3})\)。因此乘积误差趋于 \(2b^2/3\)，仅凭这一项尚不能判定最小值。
