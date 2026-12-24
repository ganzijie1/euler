# 有限阶对数矩条件下常数能移动多少

沿用[一次对数矩](gamma_period_log_moment_rate_zh.md)，设要求的最高阶为 \(N\)。定义
\[
 B(s)=\prod_{k=0}^N \frac{s-k}{s+k+4},\quad
 V_j=\frac1{|B'(j)|}=\frac{(N+j+4)!}{(j+3)!\,j!\,(N-j)!},\quad
 W_N=\sum_{j=0}^N V_j^2.
\]
对任意 \(|b-\gamma|\le 1/W_N\)，两组矩条件都有正测度解。以下推导待独立复核。

## 规定梅林变换的导数

令
\[
 R(s)=B(s)^2\sum_{j=0}^N\frac{V_j^2}{s-j}.
\]
则 \(R(j)=0,\ R'(j)=1\)。所有极点为 \(-k-4\)，阶数至多二，且在无穷处趋零。按部分分式写
\[
 R(s)=\int_0^1 x^s f(x)\,dx,\qquad
 f(x)=\sum_{k=0}^N x^{k+3}(a_k-b_k\log x).
\]
在 \(\Re s=-2\) 上 \(|B|=1\)。令 \(x=e^{-u}\)，用 Fourier 平方范数恒等式和三角不等式可得
\[
 \left(\int_0^1|f(x)|^2 x^{-3}dx\right)^{1/2}
 =\left(\int_\mathbb R|R(-2+iy)|^2\frac{dy}{2\pi}\right)^{1/2}
 \le\sum_j\frac{V_j^2}{\sqrt{2(j+2)}}\le W_N/2 .
\]
故 \(\int_0^1|f(x)|\,dx/x\le W_N/(2\sqrt2)\)。

## 正密度

令
\[
 w(t)=e^{-t}+(\gamma-b)\int_0^1 e^{-t/x} f(x)\frac{dx}{x}.
\]
扰动绝对值至多为 \(e^{-t}/(2\sqrt2)\)。换元给出
\[
 \int_0^\infty t^s w(t)dt=\Gamma(1+s)(1+(\gamma-b)R(s)),\quad \Re s>-1.
\]
取值和一次导数正好给出两组矩。此构造中的 \(\gamma-b\) 是实系数，未施加有理系数条件。

由 Stirling 公式，\(j/N=x\) 时 \((\log V_j)/N\) 一致等于
\[
 (1+x)\log(1+x)-2x\log x-(1-x)\log(1-x)+o(1).
\]
最大点 \(1/\sqrt2\) 的值为 \(2\log(1+\sqrt2)\)，故
\(W_N=(1+\sqrt2)^{4N+o(N)}\)。
因此在只使用有限阶矩和正性时，允许的 \(b\) 确实包含一个指数长度的区间。该区间内也存在有理数。
