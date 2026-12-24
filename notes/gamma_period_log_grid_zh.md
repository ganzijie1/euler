# 保留低阶矩时二阶积分可以移动的精确步长

记 \(D_n=\operatorname{lcm}(1,\ldots,n),\ K=\lfloor n/100\rfloor\)。沿用[二阶积分](gamma_period_log_second_zh.md)。固定 \(P\)，在 \(Q\) 上加整数阶乘基多项式 \(V\)，保持前 \(K\) 个普通矩不变，则二阶积分增量恰遍历 \(D_n^{-1}\mathbb Z\)。若增量 \(\eta\) 满足 \(|\eta|\le e^{-0.024n}\)，则可使
\[
 \int |V|(1+|\log t|) e^{-t}dt\le e^{-0.006n}.
\]
以下为待复核的推导。

## 分母与取整

显然增量属于上述群，因为 \(V\) 质量为零。用[整数基本块](gamma_laguerre_lattice_zh.md)
\[
 U_{j,K}\longleftrightarrow z^{j-K}(1-z)^K,\quad
 d_j=K\binom jK,\quad 2K\le j\le n.
\]
前 \(K\) 个普通矩为零，增量为 \(-1/d_j\)。全部 \(d_j\) 的最小公倍数为 \(D_n\)。事实上，对每个素数的最大幂 \(q\le n\)，取 \(j=\lfloor n/q\rfloor q>n/2\)。写
\(d_j=j\binom{j-1}{K-1}\) 即知 \(q\mid d_j\)。反向整除由增量的分母性质保证。

记 \(M=2K,\ L_j=\operatorname{lcm}(d_M,\ldots,d_j)\)。从 \(j=n\) 递减至 \(M+1\)，选择整数 \(c_j\) 使剩余量减去 \(c_j/d_j\) 后落在 \(1/L_{j-1}\) 的整数倍中。因 \(d_j/d_{j-1}=j/(j-K)\)，有 \(L_j/L_{j-1}\mid j\)，故可取 \(|c_j|\le j\)。最后用 \(c_M/d_M\) 精确实现余量。因 \(d_j\) 递增，
\[
 |c_M|\le d_M|\eta|+n^2.
\]
又 \(\log d_M=(0.02\log 2+o(1))n\)，故系数均为多项式大小。取 \(V=-\sum c_j U_{j,K}\)，各块带权范数至多 \(O(\log n)/\sqrt{\binom{2K}K}\)，得到结论。

因此在上述范围内，二阶积分能取的数取决于它模 \(1/D_n\) 的剩余。若该剩余也能自由控制，仅靠二阶小量将很难限制一次积分。

## 与最近整数问题的精确关系

假设 \(\gamma=A/B\) 为既约有理数。对[平方因子已消去](gamma_period_log_second_zh.md)的构造，记
\[
 M_n=D_n\prod_{p\le\sqrt n}p^{\lfloor\log_p n\rfloor}.
\]
则 \(R-C\gamma\in M_n^{-1}\mathbb Z\) 对充分大 \(n\) 成立。令 \(E\) 为原二阶积分。可选 \(\eta\in D_n^{-1}\mathbb Z\) 使
\[
 |E+\eta|=D_n^{-1}\|D_n E\|,
\]
其中双竖线表示到最近整数的距离。因 \(|E|\ll e^{-0.025n}\)，该增量满足上述小量限制。故能同时获得 \(O(1/D_n)\) 的二阶线性式和指数小的绝对值积分。这个精度是直接取最近格点所给出的。

要用共同分母递推推出矛盾，若取每个 \(n\) 最终分母整除 \(M_n\)，一个充分条件为二阶误差 \(o(1/(n^2 M_n))\)。实际上 \(M_n\mid M_{n+1}\)，且比值至多 \((n+1)^2\)，所以连续两次的有理逼近在充分大时必须相等。这会使 \(B\zeta(2)\) 有理。上述最近格点论证并没有给出这个额外的节省。
