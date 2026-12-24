# 单个等比节点组的正误差与实际分母

取[消对数权重](gamma_bt_binetunit_zh.md)的 \(W(X)=R(X)(1+s-sX)\)，其中 \(s=R'(1)=a+\sum_{j=1}^D(1-g^{-2j})^{-1}\)，\(g\ge2,\ a\ge0,\ D\ge1\) 为整数。令
\[
 L=g^{a+D+1},\quad h_m=H_m-1/(2m),\quad
 U=\sum_i [X^i]W(X)\,h_{g^i}.
\]
当 \(L\to\infty\)，有
\[
 0<\gamma-U,\qquad
 \log(\gamma-U)=-(D+1)(2a+D)\log g+O(D\log(D+1)+\log(1+s)),
\]
\[
 \log\operatorname{den}(U)\ge (1/2-o(1))L .
\]
所以这一组单独使用时，最简分母乘误差趋于无穷大。

## 误差

令 \(x_j=g^{-2(a+j)}\)，\(w(t)=1/(e^{2\pi\sqrt t}-1)\)。Binet 公式给出
\(\gamma+\log m-h_m=\int_0^\infty w(t)/(m^2+t)\,dt\)。
由于 \(R\) 的系数在 \(x_0,\ldots,x_D\) 上实现零点插值，对函数 \(x/(1+tx)\) 插值得
\[
 I_a=\int_0^\infty w(t)\frac{t^D\prod_{j=0}^D x_j}{\prod_{j=0}^D(1+tx_j)}\,dt,\qquad
 \gamma-U=(1+s)I_a-sI_{a+1}.
\]
插值式也可通分后比较分子得到。两积分的被积函数之比（后者除以前者）为
\[
 g^{-2(D+1)}\frac{1+tx_0}{1+tx_{D+1}}<1 .
\]
因此误差在 \(I_a\) 和 \((1+s)I_a\) 之间。除去 \(\prod x_j\) 后，积分上界是 \(D\) 阶伯努利矩，对数为 \(O(D\log(D+1))\)。在 \(1\le t\le2\) 上分母至多 \(\exp(2\sum x_j)\le e^{8/3}\)，给出固定正常数下界。

## 最简分母

取 \(A=\prod_{j=1}^D(g^{2j}-1)\)，则 \(A^2W\) 的系数全为整数。最高次系数
\[
 C=[X^{a+D+1}]A^2W=-s A g^{D(D+1)}
\]
为非零整数。对 \(L/2<p<L\) 的素数，若 \(p\nmid C\)，则 \(A^2U\) 在 \(p\) 处赋值恰为 \(-1\)。原因是除最高次项之外所有调和数下标均不超过 \(L/2\)，而 \(H_L\) 仅有 \(1/p\) 带该素数分母，\(p\nmid2L\)。故 \(p\mid\operatorname{den}(U)\)。

例外素数的对数和至多 \(\log|C|=O((\log L)^2)\)。用[素数定理](https://dlmf.nist.gov/25.16#E3)即得结论。这一论证允许 \(g,a,D\) 一起变化。不同等比组的线性组合若有多个相近的最高节点，仍需重新分析素数处的抵消。
