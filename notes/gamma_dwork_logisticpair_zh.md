# 正权重的实处与局部对数逼近

采用[正有理求积](gamma_dwork_logisticgrid_zh.md)的 \(y_j,w_j,D_N\)。固定奇素数 \(p\ge5\)，令 \(m\ge1,\ a_r=m+r/p-1/2,\ c_r=p a_r\)，取
\[
 A_{p,m}=pH_{pm}-H_m,\qquad
 B_{p,m,N}=\prod_{r=1}^{p-1}\prod_j(c_r^2+p^2y_j)^{w_j/2},
\]
实处取正根，局部对数按有理权重求和定义，与选根无关。则
\[
 |A_{p,m}-\log B_{p,m,N}-(p-1)\gamma-\log p|
 \le\frac{p-1}{N}\frac{\mathbb E Y^N}{(m-1/2)^{2N}},
\]
\[
 v_p(A_{p,m}-\log_p B_{p,m,N}-(p-1)\gamma_p)
 \ge 2N-O(\log N).
\]
取 \(m=N\)，实误差至多 \(\exp(-2(1+\log\pi)N+O_p(\log N))\)，正代数数 B 的绝对对数高度为 \(O_p(\log N)\)，次数至多 \(2D_N=\exp(O(N))\)。高度估计来自权重之和为 1 以及每个正有理底数的分子分母为 N 的多项式量级。

## 实端恒等式

对 \(a>0\) 有
\[
 \tfrac12\mathbb E\log(a^2+Y)=\psi(a+1/2).
\]
两边求导，左边由余弦 Laplace 积分等于
\(\int_0^\infty e^{-as}(s/2)/\sinh(s/2)\,ds\)，展开几何级数即为 trigamma 级数。两边在无穷远均为 \(\log a+o(1)\)。从而
\[
 \frac12\sum_r\mathbb E\log(c_r^2+p^2 Y)
 =(p-1)\log p+\sum_r\psi(m+r/p)
 =A_{p,m}-(p-1)\gamma-\log p.
\]
最后用 Gamma 乘法公式和整数平移。对 \(\log(1+Y/a_r^2)\) 展开至 \(N-1\) 阶，积分型余式在正轴上不超过 \(Y^N/(N a_r^{2N})\)，两种正测度都有相同的 N 阶矩。再用 \(w(t)\le2\pi e^{-2\pi|t|}\) 得
\(\mathbb E Y^N\le2(2N)!/(2\pi)^{2N}\)。

## 局部端恒等式

对多项式有
\[
 \mathcal B(P)=\lim_{k\to\infty}p^{-k}\sum_{j<p^k,\ j\ge0} P(j).
\]
对二项式基，由 \(\binom{p^k}{l+1}/p^k\) 直接得到。因此对次数至多 d 的整值多项式，上述有限平均和极限均有赋值下界 \(-\lfloor\log_p(d+1)\rfloor\)，系数在 \(\mathbb Z_p\) 的多项式也适用。以下对数展开可由此逐项取极限。

因为 \(c_r\) 是局部单位，展开 \(\log_p(c_r+p(X+1/2))\) 时，奇次项的 \(\mathcal B\) 值为零，偶次项由伯努利偶矩给出。这正是对 \(\log_p(c_r^2+p^2Y)/2\) 形式求期望。这里对局部级数的期望指逐项使用有理矩。故总和为
\[
 \lim_{k\to\infty}p^{-k}\sum_{j=0}^{p^k-1}
 \sum_{r=1}^{p-1}\log_p(p(j+m)+r).
\]
在 \(m=0\) 时为 \(-(p-1)\gamma_p\)，见[局部约定](gamma_dwork_diamond_zh.md)。将 m 增加 1 时，端点相减的极限为 \(\sum_r p/(pm+r)\)，故总变化量为 \(A_{p,m}\)。离散求积的前 N 阶完全一致。以后每个 k 次项的误差赋值至少
\(2k-v_p(k)-\lfloor\log_p(2k+1)\rfloor\)，用到了 \(y_j\in\mathbb Z_p\) 和公分母的奇部估计。即得局部下界。

直接减去 \(\log p\) 在实处提取 \((p-1)\gamma\)，局部 Iwasawa 对数仍为零。若 \(\gamma=q\in\mathbb Q\)，B 在实处非常接近 \(e^{A_{p,m}-(p-1)q}/p\)。已知高度只控制 B，没有把对含指数的差的实估计传递到局部。
