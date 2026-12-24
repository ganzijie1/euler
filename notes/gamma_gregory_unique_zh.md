# 长截断下同质量整数解的间距

设 \(N\ge 8M\)，c 与 b 是两个不同的整系数向量，下标 1 至 M，质量相同且都消去对数。假设二者的 [Gregory 截断](gamma_cm_gregorysmall_zh.md)都是整数。则
\[
 \|c-b\|_\infty\ge \frac{N}{4M}.
\]
因此无论质量多大，每个半径小于 \(N/(8M)\) 的最大范数球内至多一个整性解。

令 \(K=\sum_{j\ge0}t^j/(N+j),\ W=1/(\log^2((1-t)/t)+\pi^2)\)，定义
\[
 I_k=\int_0^1t^{N-2-k}(1-t)^k WK\,dt,\qquad 0\le k<M.
\]
有 \(K'\ge0,\ |W'/W|\le 1/(\pi t(1-t))\)。对 \(t^{N-2-k}(1-t)^{k+1}WK\) 的导数积分，端点值为零，得到
\[
 (N-2-k-1/\pi)I_{k+1}\le(k+1+1/\pi)I_k,\quad 0\le k<M-1.
\]
所以 \(I_{k+1}/I_k\le q=2M/N\)。又 \(K\le -\log(1-t)/t\)，故 \(I_0\le H_{N-2}/(\pi^2(N-2))\)。更便于使用的界为 \(K\le 1/(N(1-t))\)，代入后利用
\(\int_0^1 W(t)\,dt/(t(1-t))=1\)
得 \(I_0\le1/N\)。

记 \(a=c-b\)，令 \(l\) 为满足 \(a_{l+1}\ne0\) 的最小非负整数。若 \(A=\|a\|_\infty<N/(4M)\)，则
\[
 0<I_l(1-Aq/(1-q))\le\left|\sum_{k=0}^{M-1}(-1)^k a_{k+1} I_k\right|
 \le AI_0/(1-q)<1.
\]
中间的量是两个截断和之差的绝对值，矛盾。

应用于[显式权重的有符号余项](gamma_ein_scale_signed_zh.md)，取 \(M=2d\)。若 \(N\log^2N\ge D d h_d\)，则 \(N\ge \exp((1/2-o(1))d\log d)\)。在以 Dv 为中心、半径 \(\exp(o(d\log d))\) 的取整范围内，即使可选向量极多，也至多有一个通过该长度的整性检验。
