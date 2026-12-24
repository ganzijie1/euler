# 匹配欧拉常数时的极限问题

沿用[总变差极限](gamma_dwork_logisticlimit_zh.md)。设 \(c>c_*,\ \sigma=2/\sqrt c\)，令
\[
 g(x)=-\int_\sigma^\infty\frac{e^{-t}\cos(tx)}{t}\,dt,\qquad
 \ell(x)=\tfrac12\log((1+x^2)/4).
\]
记 \(B_\sigma\) 为前篇去掉格点约束后的函数空间。若实权重同时满足矩条件和 \(\sum w_j\ell(\sqrt j)=s\)，\(0\le j<b\)，则最小总变差极限为
\[
 V(s)=\sup\left\{\mathbb E f(X)+a(\mathbb E g(X)+s+\gamma):
 f\in B_\sigma,\ a\in\mathbb R,\ 
 |f(\sqrt j)+ag(\sqrt j)|\le1\ \ (j\ge0)\right\}.
\]
允许整数权重除以 D 且对数误差至多 \(N!/(b-N-1)^{N+1}\) 时极限相同。对于 \(s=-\gamma\)，上式直接是 \(f+ag\) 的期望，目标不再显式含有待求常数。

## 对数余项

令 \(R=\sqrt{b-1}\)，在 \([-R,R]\) 上从 \(\ell\) 去掉偶 Chebyshev 展开的前 \(N+1\) 项，余项记为 \(g_N\)，区间外仍用原函数减去同一多项式。由复对数展开，
\[
 g_N(x)=-\sum_{j>N}\frac{r^j}{j}\cos(2j\arcsin(x/R)),\qquad
 r=\frac{\sqrt b-1}{\sqrt b+1}.
\]
由于 \(\log r=-2/R+O(R^{-3})\)，局部一致地由 Riemann 和得到 g。由几何和及分部求和，\(g_N(x)=O_c(1/|x|)\) 在 \(0<|x|\le R\) 上成立。故 \(\sup_{[-R,R]}|g_N-g|\to0\)。由[区间外估计](gamma_dwork_logisticthreshold_zh.md)，\(\mathbb E g_N(X)\to\mathbb E g(X)\)。

矩条件下对 \(g_N\) 的权重求和等于 \(\mathbb E g_N(X)+s+\gamma\)，因为 \(\mathbb E\ell(X)=-\gamma\)。实权重对偶问题遂成为上述极限式的有限版本。有限版本的 a 一致有界，由[对数行距离下界](gamma_dwork_logisticshort_zh.md)可知。其余多项式部分在格点上一致有界。沿用前篇的紧性证明得到上界。反向先将 f 缩放至 \(f((1-\epsilon)x)\) 再作 Chebyshev 截断，利用 g 在无穷远处趋零和 \(g_N\) 的一致逼近，得到下界。用前篇整数舍入，且有限对偶最优 a 一致有界，得整数近似版。

## 可以检验的等价条件

极限也等于下列最小值，记 \(\rho(t)=\mathbb E\cos(tX)=t/\sinh t\)。
\[
 \min_{\mu\in\ell^1}\sum_{j\ge0}|\mu_j|,\qquad
 \sum_j\mu_j\cos(t\sqrt j)=\rho(t)\ (|t|\le\sigma),\quad
 \sum_j\mu_jg(\sqrt j)=\mathbb E g(X)+s+\gamma .
\]
事实上有限最优权重取逐点收敛子列，借助 \(g_N\) 一致估计及 g 趋零保留最后一行。对带宽小于 \(\sigma\) 的余弦乘以窄带的平方 sinc 衰减因子，按前篇的多项式截断保留该行，再令衰减因子趋于 1，得到整个闭区间上的等式。

反向，任何这样的 \(\mu\) 都精确匹配 \(B_\sigma\) 的期望。可把 f 先缩放至较小带宽，再乘平方 sinc 因子使其可积，且总带宽仍严格小于 \(\sigma\)。所得函数的 Fourier 变换在带宽外为零，平移积分直线即可，因为在高为 y 的水平线上，其绝对值积分为 \(O_f(e^{\sigma' |y|})\)，其中 \(\sigma'<\sigma\)。由 Fourier 反演及有界收敛得所需结论。

因此加入对数行是否严格增加最小代价，等价于未加该行的最小总变差测度中是否有一个同时满足最后一行。上式只给出此判别，尚未证明严格性。
