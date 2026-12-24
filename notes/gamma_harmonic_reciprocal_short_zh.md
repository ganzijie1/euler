# 只需对数长度调和数的倒数项判据

取 \(0<\epsilon<1/5\)。以下由[单底数证明](gamma_harmonic_reciprocal_single_zh.md)及其所用的曲线周期子空间定理推出。记 \(D=\lceil\log_2 n\rceil\)，取最小的 \(M=2^\ell\ge D\)。定义
\[
 h(x)=H_x-\frac1{2x}+\sum_{j=1}^{D-1}\frac{B_{2j}}{2j x^{2j}},\qquad
 a_n=h(2M)-h(M),\qquad g_n=h(M)-\ell a_n.
\]
其中 \(B_j\) 为 Bernoulli 数。则 \(\gamma\) 无理等价于无穷多个 \(n\) 满足
\[
 \min_{\substack{1\le|m|\le n,\ j=1,2\\s=\pm1}}
 \|n a_n+m g_n^j-s/n\|<n^{-1-\epsilon}.
\]

## 估计截断

调和数的 Euler–Maclaurin 展开余项满足
\[
 |h(x)-\log x-\gamma|
 \le\frac{|B_{2D}|}{2D x^{2D}}
 \le4(2\pi)^{-2D}(2D-1)!/x^{2D}
 \ll\pi^{-2D}.
\]
最后一步使用 \(x\ge D\)。第一步也可由
\[
 H_x-\log x-\gamma-\frac1{2x}
 =-2\int_0^\infty\frac{t\,dt}{(x^2+t^2)(e^{2\pi t}-1)}
\]
对分母作有限几何展开得到。因为 \(2\log_2\pi>3\)，对全部允许的参数有
\[
 n a_n+m g_n^j=n\log2+m\gamma^j+O(n^{-2}).
\]
这里 \(2M<4D\)。

## 处理有理线性关系

若 \(\gamma\) 有理，则 \(\gamma,\gamma^2\) 都有理，两个幂次都由单底数证明的有理分支排除。

若 \(\gamma\) 无理，至少有一个 \(j=1,2\) 使 \(1,\log2,\gamma^j\) 有理线性无关。否则 \(\gamma=a+b\log2\) 且 \(a,b\) 有理、\(b\ne0\)，平方后 \((\log2)^2\) 能写成 \(1,\log2\) 的有理线性组合，与 \(\log2\) 超越矛盾。对线性无关的那组采用前文的相邻尺度论证，把 \(\gamma\) 换成 \(\gamma^j\)。所得 \(m\) 已经满足 \(1\le|m|\le n\)，且误差为 \(o(n^{-1-\epsilon})\)。代入有理近似即得判据。

[整数检验](verify_gamma_harmonic_reciprocal_short.py)取 \(\epsilon=3/16\)，在 \(8\le n\le1024\) 的 1017 个下标中有 968 个满足条件。另外单独测试 \(2^{11},\ldots,2^{16}\)，均有解。例 \(n=65536,\ m=-40150,\ j=2,\ s=-1\) 时，所检验的量离整数 32049 的距离约为 \(4.4454\cdot10^{-7}\)。有限结果未给出无穷性。

## 成批命中

若 \(\gamma\) 无理，则任取 \(0<\rho<1/5-\epsilon\)，存在无穷多个 \(X\)，使 \([X,2X]\) 至少有 \(X^\rho\) 个命中下标，且可取成等差数列。事实上选 \(A>2\) 使 \(1/(2A+1)>\rho+\epsilon\)。沿单底数证明的好尺度，取 \(L_*=(u|t|)^{-1/2}, X=u L_*\)，则 \(L_*\gg X^{1/(2A+1)}\)。让整数 \(L\) 遍历
\[
 L_*\le L\le L_*(1+X^{-\epsilon}/10).
\]
对 \(n=Lu,m=Lv\)，有
\[
 |Lt-s/n|=\frac{|(L/L_*)^2-1|}{n}
 \le 0.21 X^{-\epsilon}/n .
\]
调和数的截断误差为 \(O(n^{-2})\)，故全段命中。区间包含的整数个数最终超过 \(X^\rho\)。反向只需无穷多次命中即可。这一加强同样依赖无理分支的好尺度存在。
