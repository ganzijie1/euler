# 欧拉常数研究进展｜移位整数基与截断对数的格指数

接续[临界带](gamma_progress_20261223r_zh.md)。本轮没有证明欧拉常数无理。以下结果为待复核的研究推导。

## 受限分母下的精确分界

考虑
\[
 P(t)=\sum_{j=0}^N (c_j+b_j(\log t-H_j))t^j/j!,\qquad
 c_j,b_j\in\mathbb Z,\quad a=\sum c_j,\quad b=\sum b_j.
\]
它的指数权积分为 \(a-b\gamma\)。令 \(m_N\) 为 \(1\le b\le e^{\sqrt N}\) 时 \(\int|P| e^{-t}dt\) 的最小值。

[精确衰减率](gamma_period_shifted_dichotomy_zh.md)给出
\[
 \begin{aligned}
 \gamma\in\mathbb Q &\Longrightarrow
 \log(1/m_N)\sim\tfrac12\sqrt N\log N,\\
 \gamma\notin\mathbb Q &\Longrightarrow
 \liminf \log(1/m_N)/\sqrt N=1,\quad
 \limsup \log(1/m_N)/\sqrt N=\mu(\gamma)-1.
 \end{aligned}
\]
缺少对 \(m_N\) 在无穷多个次数上不太小的独立证明。

## 整性来源

[精确格指数](gamma_period_log_smith_zh.md)在有理假设下控制截断消失条件的常数项。固定有理平移后，对充分大 \(K\)，若在首 \(K+1\) 项要求完全消失，则 \(b\) 的可选集合为 \(M_K\mathbb Z\)，其中
\[
 p^r\mid M_K\quad\Longleftrightarrow\quad
 rp^r-(r-1)p^{r-1}\le K.
\]
[Hermite 检查](../check_gamma_period_log_smith.py)以未平移对数矩阵核对 56 个次数，全部通过。

[一致取整](gamma_period_shifted_uniform_zh.md)和[正性构造](gamma_period_shifted_positive_zh.md)分别给出范数和正积分的上界。[互素条件](gamma_period_shifted_primitive_zh.md)与[奇偶条件](gamma_period_shifted_divisor_zh.md)给出不同的等价检验。40 阶互素对例子的带符号积分绝对值小于 \(5.75\cdot10^{-18}\)，仅为有限计算。[对偶限制](gamma_period_shifted_dual_zh.md)解释了用固定无理数作剩余检测时受到的算术约束。

[有限尺度夹逼](gamma_period_shifted_finite_zh.md)在 \(N=641534000000000,\ H=\log(d-1)\) 上利用已有相邻分数，得到
\(15/(16d)<m(N,H)<1.07/d\)，其中 \(d\) 是贝塞尔证书中的一个分母。\(H\) 约为 \(\sqrt N\)，此处没有取两者严格相等。

[1450 万位整数检验](gamma_fourteen_half_million_bound_zh.md)已经通过，若 \(\gamma=u/v\) 则 \(v\ge2^{48168057}>10^{14500029}\)。这次还记录两个精确间距的位数，并在 \(N=33387551^2\) 上得到
\[
 1.000000036 < \frac{\log(1/m(N,\sqrt N))}{\sqrt N}<1.000000079 .
\]
此处采用严格相等的 \(H=\sqrt N\)。
