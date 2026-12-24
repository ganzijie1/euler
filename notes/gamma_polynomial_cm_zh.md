# 局部对数和分圆权重之间的同余

[多项式大小的局部调节](gamma_polynomial_local_zh.md)所用的函数在 \(\mathbb Q_p\) 上与 Kashio 对数 Gamma 函数的一种特例一致，见 [Finat 命题 5.1、5.2](https://arxiv.org/pdf/1702.04200#page=13)。实际的倍乘公式见该文定理 4.8。直接把经典 Gamma 等式中每个项替换为局部值会遇到递推差异。例如在 \(x=p(1+p)\) 处，经典递推产生 \(\log x\)，Morita 对数的相应增量为零，而 \(\log_p x\ne0\)。

## 整数取值的权重差

对正有理数 \(r_i\)、整数 \(a_i\)，要求 \(a_ir_i\in\mathbb Z\)，令
\[
 B=\prod_i\Gamma(1+r_i)^{a_i},\quad W_B(u)=\sum_i a_i\{ur_i\}.
\]
模各分母解释 \(u\in\widehat{\mathbb Z}^\times\)。整数参数在这里赋予零权重，常数列不影响以下差值。令 \(u_p\) 的 \(p\) 分量为 2，其他分量全为 1，记
\[
 Z_p(B)=W_B(1)-W_B(u_p)\in\mathbb Z .
\]
在[权重导子](gamma_weight_tangent_zh.md)中所列预印本假设下，此值是一个对数导子在 \(B\) 处的取值，任何代表同一 \(B\) 的有理 Gamma 单项式都给出同一值。直接的权重等式只用分数部分计算。

设 \(X_p=\sum_i a_i F_p(1+r_i)\)。则对 \(p\ge5\) 有
\[
 X_p\equiv Z_p(B)\equiv-\sum_{p\mid\operatorname{den}(r_i)}a_i r_i\bmod p.
\]
第一种计算由局部函数的两部分给出。第二种计算中，分母与 \(p\) 互素的项不变，其余项有 \(p\mid a_i\)，故小数部分的取整修正消失。所用的单位代表模 \(p\) 为 2。

## 可分别指定权重差的整个局部极限

对每个 \(p\ge5\) 指定 \(\xi_p\in\mathbb Z_p\)。在[多项式构造](gamma_polynomial_local_zh.md)中令 \(B_p^{\rm corr}\) 为修正项 \(Y_{p,\infty}\) 的指数。选 \(T>m\) 为素数，于是
\[
 p\nmid Z_p(B_p^{\rm corr}),\qquad
 Z_l(B_p^{\rm corr})=0\quad(5\le l\le m,\ l\ne p\text{ 为素数}).
\]
后式成立是因为所有分母均整除 \(p\) 幂乘 \(T\)。用 \(Z_p\) 代替 \(X_p\) 解同余即可得到同一个实误差界，并使
\(Z_p(B_m)\equiv \xi_p\bmod p^{\lfloor\log_p m\rfloor}\)。
此处只保证 \(X_p\) 和 \(Z_p\) 模 \(p\) 相同，单独指定其中一个的高位没有同时指定另一个。

特别地，可以去掉原始逼近，单用修正项得到实端趋于 1 的 Beta 积分乘积，其权重差的局部极限仍可任取。由此可见，单由实端的快速收敛、各节点的整数性以及多项式大小限制，不能推出这种权重差在取极限时连续。
