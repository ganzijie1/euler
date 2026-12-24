# 实数端的唯一临界缩放

用[变参数的超几何比较](gamma_quantum_allp_zh.md)，置 \(\alpha=a/p,\ \beta=1-\alpha,\ T=p^2z\)。当 \(0<T<1\) 时，
\[
 U_a(z)=\frac{T}{p^2}\exp(B(T)/F(T)),\qquad
 F=\sum_{n\ge0} b_n T^n,\quad b_n=\frac{(\alpha)_n(\beta)_n}{n!^2},
\]
\[
 B=\sum_{n\ge0} b_n h_n T^n,\qquad
 h_n=\sum_{j=0}^{n-1}\left(\frac1{j+\alpha}+\frac1{j+\beta}-\frac2{j+1}\right).
\]
这是对带参数的两解取一阶变形所得。\(h_n\) 严格递增到 \(h=-2\gamma-\psi(\alpha)-\psi(\beta)\)。同时 \(b_n\sim\sin(\pi\alpha)/(\pi n)\)，所以 \(B/F\to h\)。

事实上 \(B/F\) 的每个正阶系数为正。记这些系数为 \(d_i\)，由
\(b_n h_n=\sum_{i=1}^n b_{n-i} d_i\)，用第 n 个方程减去前一个乘 \(b_n/b_{n-1}\) 的方程。因 \(b_n/b_{n-1}\) 递增，归纳得到 \(d_n\ge b_n(h_n-h_{n-1})>0\)。因此 \(U_a\) 的级数在 \(0\le T<1\) 收敛，极限为 \(e^h/p^2\)。

由[贝塞尔逆函数](gamma_quantum_mirror_zh.md)可知，
\[
 G_c(z)=Z(cU_a(z))/c
\]
在正实轴上恰好到 \(T=1\) 才发散到无穷的唯一正实参数为 \(c=c_{a,\infty}=p^2\exp(\psi(\alpha)+\psi(\beta))\)。更小的正参数在端点有界，更大的在到达端点前已经发散。利用正系数，临界情形的复收敛半径恰为 \(1/p^2\)。

## 临界点的增长

由 \(d\log U_a/dT=1/(T(1-T)F(T)^2)\)，当 \(T\uparrow1\) 时，
\[
 h-\log(p^2 U_a)\sim\frac{\pi^2}{\sin^2(\pi\alpha)\log(1/(1-T))}.
\]
于是
\[
 \sqrt{c_{a,\infty}G_{c_{a,\infty}}(z)}
 =\tfrac14\log\log(1/(1-T))
 +\tfrac14\log(2\sin^2(\pi\alpha)/\pi)+o(1).
\]

这个实数端条件和有限处的过收敛条件都唯一决定相应缩放。两个条件的定义只涉及有理幂级数的复合与收敛，但分别在不同完备域中进行。
