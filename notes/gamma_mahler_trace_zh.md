# 二次幂单位根上的积分求和

取[二进积分](gamma_mahler_primitive_zh.md) \(F\)，令 \(h=2^b,\ b\ge1\)。对 \(|z|<1\) 有
\[
 \sum_{\zeta^h=-1}F(\zeta z)
 =F(z^h)+\tfrac12 z^h-b\log(1+z^h).
\]
因此沿实轴 \(z\uparrow1\) 有
\[
 \sum_{\zeta^h=-1} F(\zeta)=\gamma-b\log2,\qquad
 \prod_{\zeta^h=-1}\exp F(\zeta)=e^\gamma/h.
\]

## 有限恒等式

令 \(F_K\) 表示只保留 \(A(x^2)\) 中 \(x^2,\ldots,x^{2^K}\) 这 \(K\) 项的积分，\(F_0=0\)。第 \(j\) 项为
\[
 \frac12\int_0^z x^{2^j-1}\frac{1-x}{1+x}\,dx
 =P_{2^j}(z)-\log(1+z),\qquad
 P_d(z)=\sum_{n=1}^{d-1}\frac{(-1)^{n-1}z^n}{n}-\frac{z^d}{2d}.
\]
这里 \(d\) 为偶数，对数取零点附近值为零的分支。单位根求和把 \(z^n\) 映为零，除非 \(n=hl\)，此时映为 \(h(-1)^l z^{hl}\)。故 \(j<b\) 时多项式部分消失，\(j=b\) 时贡献 \(z^h/2\)，而 \(j>b\) 时得到 \(P_{2^{j-b}}(z^h)\)。又 \(\prod_{\zeta^h=-1}(1+\zeta z)=1+z^h\)。因此对 \(K\ge b\) 有
\[
 \sum_{\zeta^h=-1} F_K(\zeta z)=F_{K-b}(z^h)+z^h/2-b\log(1+z^h).
\]
圆盘内逐项取极限得到函数恒等式。因求和点均不等于 \(-1\)，且 \(A(r)=O(1+\log(1/(1-r)))\)，径向积分绝对收敛，边界取极限合法。

## 截断和端点

由交错调和数恒等式 \(P_{2^j}(1)=U(2^j)-U(2^{j-1})\)，有
\[
 \sum_{\zeta^h=-1}F_K(\zeta)=U(2^{K-b})-K\log2 .
\]
与极限的差恰为 \(V(2^{K-b})\)，其中 \(V(n)=\gamma+\log n-U(n)>0\)。求和将截断层数减少 \(b\)。不同层的极限值之差完全由 \(\log2\) 决定。所有这些等式仍与 \(\gamma\) 为有理数的假设相容。
