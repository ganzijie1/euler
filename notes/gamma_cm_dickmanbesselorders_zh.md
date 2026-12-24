# 有理阶贝塞尔乘积的有限部

对 \(-1/2<a\le1/2\) 设
\[
 C_a=\lim_{X\to\infty}\left(2\int_0^X I_a(t)K_a(t)\,dt-\log(8X)\right).
\]
则
\[
 C_a=-2\log 2-\psi(1/2+a).
\]
任意两个不同有理阶的 \(C_a\) 之差都是超越数。因此所有这些有限部中至多有一个代数数。\(C_0=\gamma\) 仍可能是唯一例外。

## 计算

沿用[零阶的积分推导](gamma_cm_dickmanbesselmellin_zh.md)。取 \(0<u<\min(1,1+2a)\)，置 \(b=(1-u)/2\)。由 \(K_a\) 的实积分及 \(I_a\) 的级数，
\[
 \int_0^\infty t^{s-1}K_a(t)\,dt=
 2^{s-2}\Gamma((s+a)/2)\Gamma((s-a)/2),\qquad s>|a|,
\]
\[
 I_a(t)=\sum_{j\ge0}\frac{(t/2)^{2j+a}}{j!\Gamma(1+j+a)} .
\]
逐项积分后，对 \((b)_j/(1+a)_j\) 使用 Beta 积分，再求和 \(\sum (b+a)_j v^j/j!\)，得到
\[
 8^{-u}u\int_0^\infty 2I_a(t)K_a(t)t^{-u}\,dt
 =16^{-u}\Gamma(1+u)
 \frac{\Gamma(b+a)\Gamma(b)}
 {\Gamma(1+a-b)\Gamma(1-b)}.
\]
因 \(2I_aK_a=1/t+O_a(t^{-2})\) 在正无穷成立，右侧在 0 的导数即为 \(C_a\)。代入 \(\psi(1/2)=-\gamma-2\log2\) 给出公式。

## 超越性

对 \(0<r\le1\) 的有理数，用
\[
 \psi(r)+\gamma=\int_0^1(1-t^{r-1})/(1-t)\,dt.
\]
令 \(r=p/q,\ t=v^q\)，被积式成为
\(q(v^{q-1}-v^{p-1})/(1-v^q)\)。它是真分式，1 处可去，其他极点均为单极点且为单位根。故积分为代数数对数的代数系数线性组合。两个不同的 r 给出不同值，因为 \(\psi\) 严格递增。由 [Baker 的非零线性形式定理](https://www.cambridge.org/core/journals/mathematika/article/abs/linear-forms-in-the-logarithms-of-algebraic-numbers-iii/C3A7D8C6F454E237D6A3FBAD8DBD006D)，差为超越数。这与 [Murty 与 Saradha 关于有理参数 digamma 值的工作](https://doi.org/10.1016/j.jnt.2006.09.017) 使用的对象密切相关。

例如 \(C_{-1/4}-C_{1/4}=\pi\)，\(C_{1/2}-C_0=-2\log2\)。上述证明未判断任何给定的单个 \(C_a\) 是否代数。
