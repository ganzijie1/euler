# 把节点对数合成阶乘对数时的绝对误差下界

设 \(L=L_n\)，取次数至多 \(2n-1\) 的实多项式 \(R\)，使各根 \(x_j=a_j^2\) 处有 \(R(x_j)=x_j L'(x_j)^2\)。这些条件令 Gauss 求积的对数项全部权重为 1。由[求积余项](gamma_laguerre_jensen_zh.md)得
\[
 \log(n!)-\int_0^\infty R(t)\log t\, e^{-t}dt
 =\int_0^\infty R(-s)r(s)/L(-s)^2\,ds .
\]
这里 \(\int R(t)e^{-t}dt=n\)，故对有理 \(R\)，左边形如 \(\log(n!)+n\gamma-\mathbb Q\)。一致地有
\[
 \int_0^\infty |R(-s)|r(s)/L(-s)^2\,ds\ge n^{-O(1)}.
\]
因此要求余项指数小时，必须利用符号抵消。

## 证明

令
\[
 f(z)=\frac{R(-z^2)}{L(-z^2)^2}
 \prod_j\left(\frac{z-ia_j}{z+ia_j}\right)^2 .
\]
此函数在闭上半平面无极点，且在实轴绝对值等于原有理函数的绝对值。在最小根对应点取极限得
\[
 |f(ia_1)|=\frac1{16a_1^2}
 \prod_{j>1}\left(\frac{a_j-a_1}{a_j+a_1}\right)^2.
\]
由 \(\sum 1/x_j=n,\ \sum 1/x_j^2=n(n+1)/2\) 得 \(1/n\le x_1\le2/(n+1)\)。由前文根距 \(a_j-a_1\gg(j-1)/\sqrt n\) 及 \(\log(1+t)\le t\)，乘积至少为 \(n^{-O(1)}\)。

对 \(zf(z)/(z+i)^2\) 在 \(ia_1\) 用 Cauchy 积分公式，得到
\[
 \frac{a_1}{(1+a_1)^2}|f(ia_1)|
 \le \frac1{2\pi a_1}\int_\mathbb R
 \frac{|u|\,|f(u)|}{1+u^2}\,du .
\]
用 \(s=u^2\) 及 \(r(s)\ge1/(s+2n+1)\) 即得断言。
