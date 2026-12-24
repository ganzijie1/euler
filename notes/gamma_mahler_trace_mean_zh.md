# 二次幂求和关系中的平均值

设 \(H(z)=\sum_{n\ge1}c_n z^n\) 在单位圆盘内收敛，满足
\[
 H(iz)+H(-iz)=H(z^2).
\]
置 \(b_m=m c_m\) 对奇数 \(m\) 成立。若
\[
 \sum_{m\le X,\ m\text{ 奇}} b_m=\lambda X+o(X),
\]
则原级数在 1 处收敛，且 \(H(1)=2\lambda\log 2\)。

事实上 \(c_{2^jm}=-2^{-j}c_m\) 对奇数 \(m\) 和 \(j\ge1\) 成立。因此
\[
 \sum_{n\le N}c_n
 =\sum_{j\ge0}2^{-j}\sum_{\substack{N/2^{j+1}<m\le N/2^j\\ m\text{ 奇}}}b_m/m.
\]
由分部求和，内和一致有界，且固定 \(j\) 时趋于 \(\lambda\log2\)。逐项取极限即得。

由此可见，任意满足 \(\sum_{m\le X,\ m\text{ 奇}}b_m=o(X)\) 的改动都无法改变端点值。对[三进制改动](gamma_mahler_trace_freedom_zh.md)，有
\[
 \lambda=\tfrac12\sum_{j\ge J}t_j/3^j.
\]
这是按 \(3^j\mid m\) 的奇数计数得出的，误差为 \(O(\log X)\)。若 \(t_j\) 最终周期，则改变量为 \(\log2\) 的有理倍数。

## 原函数的奇数系数

对[二进积分](gamma_mahler_primitive_zh.md)，从导数 \(\Theta F(z)=K(z)A(z^2)/2\) 直接读出
\[
 m[z^m]F(z)=-\lfloor\log_2m\rfloor\qquad (m\text{ 奇}).
\]
在 \(N=2^k\) 上精确求和得
\[
 \sum_{m<N,\ m\text{ 奇}}m[z^m]F(z)
 =-\sum_{j=1}^{k-1}(N/2-2^{j-1})
 =-(k-2)N/2-1.
\]
因此只要两个解的奇数系数和在所有 \(X\) 上相差 \(o(X)\)，两者的端点相同。这是端点保持条件，仍没有推出端点取值的算术性质。
