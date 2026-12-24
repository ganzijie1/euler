# 逼近精度与权重绝对值的代价

设[正核](gamma_cm_logpositive_zh.md)给出 \(B-A=1,\ I=\delta\to0^+\)。用无量纲量
\[
 K=\frac{\sum_j j|c_j|}{\sum_j jc_j}
\]
衡量正负系数之间的抵消。允许任意阶数和有限支撑，有绝对常数 \(c>0\) 使 \(\log K\ge c/\delta\)。

事实上 \(B=1+m(H_{m-1}-\gamma+\delta)\)。Jensen 给出 \(\delta\ge-\log(1-1/B)\ge 1/B\)。故 \(B\to\infty,\ m\to\infty,\ B/m\sim\log m\)。令 \(T\) 具有密度 \(W/B\)，则
\[
 \mathbb E[(T-1)\log T]=\delta/B,\quad
 \mathbb E|\log T|\le C\sqrt{\delta/B}.
\]
第二式在 \(1/2\le T\le2\) 用 Cauchy 不等式，外部用 \(|T-1|\ge1/2\)。取 \(\tau=(2C)^{-1}\sqrt{B/\delta}\)，由 \(|e^{ix}-1|\le|x|\) 得
\[
 1/2\le |\mathbb E[T^{i\tau}]|
 =\frac{|\Gamma(m+i\tau)|}{\Gamma(m)}
 \left|\frac{\sum_j jc_j j^{-i\tau}}{mB}\right|
 \le K\frac{|\Gamma(m+i\tau)|}{\Gamma(m)} .
\]
从 Gamma 函数的 Euler 乘积得
\[
 \log\frac{\Gamma(m)}{|\Gamma(m+i\tau)|}
 =\tfrac12\sum_{k=m}^\infty\log(1+\tau^2/k^2)
 \gg\min(\tau,\tau^2/m).
\]
只需取 \(\max(m,\lceil\tau\rceil)\) 至其两倍的项。由 \(B\ge1/\delta,\ B/m\ge1\) 得所述结论。

反向给定足够小的正数 \(\delta=\gamma-y\)，\(y\) 有理，取 \(N=\lceil C_1/\delta\rceil\)。由[高度估计](gamma_cm_logheight_zh.md)存在 \(K\le e^{O(1/\delta)}\) 的有理权重。故最小可能的 \(\log K\) 恰为 \(\Theta(1/\delta)\)，即使不限制支撑和共同分母也是如此。

若 \(y=u/v\) 且 \(v\delta\to0\)，则 \(\log K/v\to\infty\)。因此当以这种正核证明无理性时，权重的抵消倍数必超过 \(v\) 的任意固定指数函数。该估计没有约束 \(v\delta\) 的下界。
