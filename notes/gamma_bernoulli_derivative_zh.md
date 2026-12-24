# 中心阶乘导数的两种有理积分

设 \(w(t)=1/(e^{2\pi\sqrt t}-1)\)，并记
\[
 C_m(t)=\frac2{(2m)!}\prod_{j=0}^{m-1}(t+j^2),\qquad
 B_m^*=\frac1{2m(2m+1)\binom{2m}m}.
\]
对 \(m\ge1\)，有
\[
 \int_0^\infty C_m'(t)w(t)\,dt=B_m^*,\qquad
 \int_0^\infty C_m'(t)w(t/4)\,dt=2(m+1) B_m^* .
\]
因此[双尺度密度](gamma_bernoulli_bracket_zh.md)的积分为 \((1+b(2m+1))B_m^*\)。

## 生成函数

取 \(u=\arcsin(z/2)\)。由双曲余弦的微分方程比较系数得到
\[
 \sum_{m\ge1} C_m(t) z^{2m}=2(\cosh(2u\sqrt t)-1).
\]
求 \(t\) 导数再以 \(w(t)\) 积分，用 \(x=\sqrt t\)，得到
\[
 F(z)=4u\int_0^\infty\frac{\sinh(2ux)}{e^{2\pi x}-1}\,dx
 =1-u\cot u .
\]
最后一步用几何级数及余切的部分分式。对 \(0<z<1\)，所有交换也可由非负项逐项积分得到。换成 \(w(t/4)\) 等于将 \(u\) 换为 \(2u\)，且
\[
 1-2u\cot(2u)=2F+zF',\qquad
 (1-z^2/4)zF'+F=z^2/4.
\]
比较系数得到两式。[精确检验](verify_gamma_bernoulli_derivative.py)对 \(m=1,\ldots,128\) 核对两列积分。

## 保留常数的条件

单独使用导数多项式的积分只给出有理数。若选 \(R(t)=c+(t+n^2)\sum_m a_m C_m'(t)\)，则
\[
 \int_0^\infty \frac{R(t)\rho(t)}{t+n^2}\,dt
 =c\big(\gamma-(1-b)f_n-b f_{n/2}\big)
 +\sum_m a_m(1+b(2m+1))B_m^* .
\]
因此需要 \(c\ne0\)，还要令 \(R\) 的带权积分严格非零且小到足以清分母。若一切 \(a_m\) 与 \(c\) 非负，则第一项的积分下界仍然存在。
