# 指数分布的归一化与平移不变性

令 \(f(x)=\exp(x-e^x)\)，\(f_c(x)=f(x-c)\)。则
\[
 \int_{\mathbb R}f_c(x)\,dx=1,\qquad
 -\int_{\mathbb R} x f_c(x)\,dx=\gamma-c,\qquad
 \int_{\mathbb R} e^x f_c(x)\,dx=e^c .
\]
任意联合积分
\(\int_{\mathbb R}\prod_j f_c^{(k_j)}(x+t_j)\,dx\)
均与 \(c\) 无关。若把各项按周期 \(a\) 求和后在一个周期上积分，结论仍然成立。因此即使加入所有高阶相关函数，所缺的仍是原点位置。指数矩等于 1 可以确定 \(c=0\)。

## 保留绝对位置的积分

对 \(a=\log4\)，令 \(D=\sum_{j\in\mathbb Z} f(x+aj)\)。引入
\[
 B_s(z)=\int_{\mathbb R} e^{sx}f(x)D(x+z)\,dx
 =\Gamma(2+s)\sum_{j\in\mathbb Z}\frac{b_j}{(1+b_j)^{2+s}},
 \qquad b_j=e^z4^j .
\]
对实 \(z\) 和 \(\Re s>-1\) 逐项积分即可。换用 \(f_c,D_c\) 后，\(B_s\) 恰乘 \(e^{sc}\)。对非负整数 \(m\)，有
\[
 B_m(z)=\prod_{j=1}^m(j+\partial_z)K(z),
 \qquad K(z)=B_0(z).
\]
这是因为 \((s+1+\partial_z)B_s=B_{s+1}\)。这些整数值因而在有理位移处分解为模值和挠点函数。零点导数则为
\[
 \partial_s B_0(z)=(1-\gamma)K(z)-
 \sum_j\frac{b_j\log(1+b_j)}{(1+b_j)^2}.
\]
对 \(z=0\)，最后的对数和是代数系数对数的绝对收敛级数。

## 整数样本能否决定导数

若只要求上述递推和所有整数值，可乘以 \(\exp(c\sin(2\pi s))\)，从而任意改变导数。若另要求 \(B_s(z)\) 是正测度的 Mellin 变换，整数矩已经唯一确定该测度。确实，令 \(t=e^x\)，测度密度为 \(e^{-t}D(\log t+z)\)。由于 \(D\) 有界，矩至多 \(C m!\)，任何具有这些矩的正测度的指数矩在参数小于 1 时都有限。由 Taylor 展开确定其 Laplace 变换，故测度唯一。这个实唯一性结论没有给出整数样本的代数关系在零点导数上成立的依据。

