# 任意阶正矩消去与小分母候选计数

继续研究[多节点逼近](gamma_mixed_christoffel_zh.md)。以下各估计把整数 \(r\ge1\) 视为固定量。令
\[
 Q(z)=\prod_{j=1}^r\frac{z-4^{-j}}{1-4^{-j}}=\sum_{i=0}^r q_i z^i,\qquad
 (1-2z)Q(z)=\sum_{i=0}^{r+1}c_i z^i.
\]
写 \(s_n=g_{2n}-g_n-\log2\)，定义 \(V_n=\sum c_i s_{2^in}\)。因为 \(\sum c_i=-1\)，\(V_n-\log2\) 为有理数。正性可以在每个阶数同时证明。

## 核函数的严格正性

由 \(s_n=\int_0^\infty e^{-nt}\tanh(t/4)\,dt/4\)，有
\[
 V_n=\int_0^\infty e^{-nt}W(t)\,dt,\qquad
 W(t)=S(t)-S(t/2),\quad S(t)=\frac14\sum_i q_i2^{-i}\tanh(t/2^{i+2}).
\]
令 \(a_i=4^{-i}\)。直接微分得到
\[
 16 S'(t)=\sum_i q_i a_i f_t(a_i),\qquad
 f_t(a)=\operatorname{sech}^2(t\sqrt a/4).
\]
这个线性泛函消去次数小于 \(r\) 的多项式，因为 \(\sum q_i a_i^{j+1}=Q(4^{-j-1})=0\) 对 \(0\le j<r\) 成立。作用在 \(a^r\) 上为 \(Q(4^{-r-1})\)，符号为 \((-1)^r\)。由插值，它等于这一常数乘以节点 \(a_0,\ldots,a_r\) 上的 \(r\) 阶差商。

由双曲余弦的无穷乘积，
\[
 f_t(a)=\prod_{\ell=0}^\infty
 \left(1+\frac{t^2a}{4\pi^2(2\ell+1)^2}\right)^{-2}.
\]
它是正随机变量的拉普拉斯变换，可取独立的形状参数 2、尺度参数 \(t^2/[4\pi^2(2\ell+1)^2]\) 的 Gamma 变量之和，期望总和有限。于是 \(t>0\) 时 \((-1)^r f_t^{(r)}(a)>0\)。差商中值定理给出 \(S'(t)>0\)，故 \(W(t)>0\)。

## 误差阶数

设 \(h=2r+1\)。在零点展开可得
\[
 W(t)=A_rt^h(1+O_r(t^2)),\qquad
 A_r=\frac{(1-2^{-h})Q(4^{-r-1})}{4^{h+1}}\,[z^h]\tanh z>0.
\]
无穷远处 \(W(t)\sim q_r2^{-r-1}\exp(-t/2^{r+2})\)，来自 \(S(t/2)\) 中最慢衰减的项。因此存在整数 \(B=B_r\ge1\)，使得对 \(0<x<1\)
\[
 x^B \le \frac{W(-\log x)}{A_r(1-x)^h}\le x^{-B}.
\]
这是因为中间比值的对数除以 \(\log x\) 在两个端点都有有限极限，内部连续。

令 \(\lambda_d\) 为 \(P(1)=1,\ \deg P\le d\) 下 \(\int_0^1 P(x)^2 W(-\log x)\,dx\) 的最小值。矩为 \(V_{j+1}\)，正定性给出唯一的有理极小多项式，且 \(\lambda_d-\log2\in\mathbb Q\)。以 \(x^B(1-x)^h\) 的极小值作下界，上界用 \(x^B P_{d-B}\) 作试验多项式。Jacobi 端点公式给出
\[
 \lambda_d=A_r(h+1)(h!)^2d^{-2h-2}(1+O_r(d^{-1})).
\]
取前一阶极小多项式再乘 \(x\) 可知 \(\lambda_d\) 严格递减。

## 有理性检验只需追踪两种例外

令 \(X=2^k,\ b_X=\log X+\gamma-g_X\)，定义
\[
 C_{k,d}=g_X+k(\lambda_d-\log2),\quad
 D_{k,d}=\operatorname{den}C_{k,d},\quad
 L=\left(12kX^2 A_r(h+1)(h!)^2\right)^{1/(2h+2)}.
\]
则 \(C_{k,d}-\gamma=k\lambda_d-b_X\)。以下取 \(r\ge2\)。对每个充分大的 \(k\)，在所有 \(d\ge0\) 中满足
\[
 D_{k,d}|C_{k,d}-\gamma|\le 1
\]
的下标至多两个，其中一个只能出现在 \(d=L+O_r(1)\)，另一个只能出现在 \(d>\eta_r\sqrt X\)，这里 \(\eta_r>0\) 足够小。

第一步，全部矩阵元 \(V_j-\log2\) 的共同分母整除固定整数乘以 \(\operatorname{lcm}(1,\ldots,2^{r+2}(2d+1))\)。克拉默法则给出
\(\log\operatorname{den}(\lambda_d-\log2)=O_r((d+1)^2)\)。由 \(\log\operatorname{den}g_X\sim X\)，对 \(d\le\eta_r\sqrt X\) 有 \(D_{k,d}\ge e^{X/2}\)。此时若满足检验条件，则 \(\lambda_d=(b_X+O(e^{-X/2}))/k\)，以渐近式反解即得 \(d=L+O_r(1)\)。

第二步，两个不同的临界次数对应的 \(C_{k,d}\) 之差为非零有理数，因 \(g_X\) 消去，分母对数为 \(O_r((L+1)^2)=o(X)\)。所以它们无法同时距 \(\gamma\) 不超过 \(e^{-X/2}\)。

第三步，当 \(d>\eta_r\sqrt X\)，有
\(0<k\lambda_d\ll_r kX^{-2r-2}\)。取 \(r\ge2\)，则整个尾段的值落在长度 \(o(X^{-4})\) 的区间。由于误差绝对值至少为 \(b_X/2\)，通过检验的有理数分母最多为 \(O(X^2)\)，两个不同有理数之间至少相距常数乘 \(X^{-4}\)，故至多一个能通过。这里要求 \(r\ge2\)，在 \(r=1\) 时同一论证仅给出 \(O(k)\) 个尾段候选。

上述计数没有证明候选存在。若能在这些候选中找到清分母后非零误差趋于零的无穷子列，就能推出 \(\gamma\) 无理。

## 利用有理假设再加强尾段门槛

设 \(m\ge1,\ r\ge 2m+1\)，若 \(\gamma\) 有理，则在 \(d>\eta_r\sqrt X\) 上必有
\[
 D_{k,d}\gg_{\gamma,r,m} X^{2m+2}.
\]
证明取 Binet 正测度 \(d\mu(t)=dt/(e^{2\pi\sqrt t}-1)\)，故 \(b_X=\int d\mu(t)/(X^2+t)\)。矩均为有理数 \(\int t^j d\mu=|B_{2j+2}|/(2j+2)\)。令 \(p_m\) 为首一正交多项式，系数有理。取 \(Y=X^2\)，
\[
 R_m(Y)=\frac1{p_m(-Y)}\int\frac{p_m(-Y)-p_m(t)}{Y+t}\,d\mu(t).
\]
则 \(R_m\) 在整数 \(Y\) 的分母为 \(O_m(Y^m)\)，由正交性
\[
 b_X-R_m(Y)=\frac1{p_m(-Y)^2}\int\frac{p_m(t)^2}{Y+t}\,d\mu(t)
 \sim Y^{-2m-1}\int p_m(t)^2\,d\mu(t)>0.
\]
另一方面 \(k\lambda_d\ll_r kX^{-2r-2}=o(X^{-4m-2})\)。故 \(\gamma-R_m(Y)-C_{k,d}\) 严格为正且量级为 \(X^{-4m-2}\)。若 \(\gamma\) 有理，按分母间距即得结论。

特别地，对任意有理数序列 \(a_k\) 只要在无穷多 \(k\) 上同时满足
\[
 |a_k-(g_X-k\log2)|=o(X^{-4m-2}),\qquad
 \operatorname{den}a_k=o(X^{2m+2}),
\]
相同论证就推出 \(\gamma\) 无理。这一步允许不用极小多项式。
