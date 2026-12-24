# 允许稠密整数权重时的最简分母下界

沿用[整数次代换](gamma_gregory_nearhalf_zh.md)的 \(A_{m,N}\)。对整数权重 \(v_m\)，设
\[
 \sum v_m\ne0,\qquad v_m=0\quad(m<\delta N),\quad
 \log(2+\sum |v_m|)\le N^{\theta+o(1)}
\]
其中 \(\delta>0\) 固定，\(0\le\theta<1/3\)。则无论权重有多少项，
\[
 \log\operatorname{den}\left(\sum_{m=1}^N v_m A_{m,N}\right)
 \ge (1/3-\theta-o(1)) N\log N .
\]

## 零幂和的倒数和

取 \(\theta<\alpha<\beta<1/3\)，令 Z 为 \(N^\alpha\le b\le N^\beta\) 上满足 \(\sum_m v_m m^b=0\) 的整数集合。若非空，取独立指数随机变量 \(E_b\)，速率为 b，令 \(S=\sum_{b\in Z}E_b\)。则
\[
 Q(x)=\Pr(S\le-\log x)=1+\sum_{b\in Z}d_b x^b\qquad(0<x\le1).
\]
因为各速率相异，密度卷积仍为这些指数函数的线性组合，积分即得。故
\[
 1\le|\sum v_m|=|\sum v_m Q(m/N)|
 \le \sum |v_m|\ \delta^{-T}\prod_{b\in Z}\frac b{b+T}.
\]
右侧用 \(\exp(-TS)\) 的期望估计概率。取 \(T=N^\alpha\)，由 \(\log(1+T/b)\ge T/(2b)\) 得
\[
 \sum_{b\in Z}1/b\le 2\log(1/\delta)+o(1).
\]

## 对分母的贡献

每个 b 对应的素数区间是 \((N/(b+1),N/b]\)，长度 \(y=N/(b(b+1))\)。由 [Brun–Titchmarsh 不等式](https://ndl.ethernet.edu.et/bitstream/123456789/23715/1/Hugh%20L.%20Montgomery.pdf#page=242)，其中素数个数至多为 \(O(y/\log y)\)。因 \(\log y\gg\log N\)，一个块的加权贡献 \(\sum (b+1)\log p\) 至多 \(O(N/b)\)。故全部零幂和造成的损失为 \(O_\delta(N)\)。其他块的权重高度损失为 \(O(N^{2\beta+\theta+o(1)}+N^{3\beta}\log N)=o(N)\)，沿用前述同余即可得到结论。

因此在这一范围内，若消去对数并要求有理部分为整数，则权重总和最终只能为零，目标中的 \(\gamma\) 项也一起被消去。

## 不预设权重的支撑

令 \(P(t)=\sum_{m=1}^N v_m t^{N-m}(t-1)^{m-1}\)。对整数权重，若
\[
 \int_0^1 |P(t)|g(t)\sum_{k\ge1}\frac{t^k}{N+k}\,dt\le e^{-\epsilon N}
\]
其中 \(\epsilon>0\) 固定，则所有非零下标自动落在 \([\delta N,(1-\delta)N]\)，某个 \(\delta>0\) 仅依赖 \(\epsilon\)。左侧是[原余项](gamma_gregory_nearhalf_zh.md)在积分核中取绝对值的结果。

事实上权函数至少为 \(tg(t)/(N+1)\gg t(1-t)/N\)。用 Markov 不等式在最大模点旁长 \(\gg N^{-2}\) 的区间上积分，得到 \(\|P\|_\infty\ll N^5 e^{-\epsilon N}\)。设 \(m_0\) 为最小非零下标，\(d=m_0-1\)。在 1 处 d 阶 Taylor 系数是非零整数 \(v_{m_0}\)。按 Chebyshev 展开，每个系数模长至多 \(2\|P\|_\infty\)。移位 Chebyshev 多项式 \(T_j(2t-1)\) 在 1 的 d 阶 Taylor 系数模长为
\[
 \frac{4^d}{(2d)!}\prod_{i=0}^{d-1}|j^2-i^2|\le(eN/d)^{2d},
\]
当 \(d=0\) 取右端为 1。可由 Chebyshev 微分方程递推得到。故 \(1\ll N^6e^{-\epsilon N}(eN/d)^{2d}\)，这迫使 \(d\gg_\epsilon N\)。对另一个端点用反射即可。

## 定量形式

若同时要求 \(\sum v_m\ne0\) 与 \(\sum v_m A_{m,N}\in\mathbb Z\)，则
\[
 \log(2+\sum |v_m|)\gg_\delta (N/\log N)^{1/3}.
\]
记右侧不带常数的尺度为 X。假设左边小于 \(X/K\)，在上述论证中取 \(X/K\le b\le X\)，取 \(T=X/K\)，其中 K 为充分大的固定数。零幂和块损失为 \(O_\delta(N)\)，常数与 K 无关。其他损失至多 \(O(X^3\log N)=O(N)\)。素数加权总量为 \(N\log K+O(N)\)，与整性矛盾。这个结论只限制使用整数权重的特定构造。
