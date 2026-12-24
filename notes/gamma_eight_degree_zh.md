# 正多项式的次数下界

在[多项式条件](gamma_eight_compress_zh.md)中只要求 \(p\ge0\)，令 \(d=\deg p\ge2,\ H=\max_{[0,1]}p,\ \delta=a-s\gamma\)。则
\[
 \delta\gg s\log d/d^{16}.
\]
这个估计只用实系数、对数线性约束、\(P\) 矩约束与 \(p(0)=0\)。

由[完全单调性](gamma_eight_monotone_zh.md)，
\[
 \delta=\int_0^\infty K(u)p(e^{-u})\,du.
\]
在 \(u\downarrow0\) 有 \(K(u)\asymp u^7\)，在 \(u\to\infty\) 有 \(K(u)\asymp u\)。换到 \(x=e^{-u}\) 时密度下界为常数乘 \((1-x)^7\)。由 Markov 不等式 \(\|p'\|_\infty\le2d^2H\)，最大点附近存在长度 \(1/(4d^2)\) 的区间使 \(p\ge H/2\)。故 \(\delta\gg H d^{-16}\)。

再由对数约束和 Frullani 积分，
\[
 \int_0^\infty \frac{p(e^{-u})-s e^{-u}}u\,du=0.
\]
取 \(h=d^{-2}\)。在 \((0,h)\) 上分子绝对值至多 \((2d^2H+s)u\)。故
\[
 s\int_h^\infty e^{-u}\frac{du}u
 \le O(H)+\int_h^\infty p(e^{-u})\frac{du}u
 \ll H+d^{16}\delta.
\]
最后一步用 \(uK(u)\gg h^8\) 于 \(u\ge h\)。左端至少为常数乘 \(s\log d\)，即证。

当 \(1\le s\delta\le4\)，结合构造得到最小次数介于常数乘 \(s^{1/8}\log^{1/16}s\) 和常数乘 \(s^{1/8}\log^{35/48}s\) 之间。因此在这一间距下，幂指数 \(1/8\) 已经最优。

