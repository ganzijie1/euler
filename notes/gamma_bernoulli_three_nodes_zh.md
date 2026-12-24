# 三个光滑下标给出的 Bernoulli 分布判据

写 \(L_n=\operatorname{lcm}(1,\ldots,n)\)，\(D_n=2 L_{n+1}L_{\lceil\sqrt{n+1}\rceil}^2\)。对每个充分大整数 \(n\)，取不超过 \(n\) 的三个整数 \(m_i=2^{a_i}3^{b_i}\)，要求三个指数点的三角形面积为 \(1/2\)，并使 \(\min_i m_i\) 最大。若不唯一可按下标排序后取字典序最小者。定义整数 \(w_i\) 为
\[
 \sum_i w_i=1,\qquad \sum_i w_i a_i=\sum_i w_i b_i=0 .
\]
取 \(h=2\lfloor n/2\rfloor\)，令
\[
 X_n=D_n\sum_i w_i\sum_{j=1}^{h/2}\frac{B_{2j}}{2j m_i^{2j}},\qquad \lambda=\log(2\pi).
\]
则 \(X_n\) 约分后的分母只有 2 和 3 两种可能的素因子，且
\[
 \|X_n-D_n\gamma\|\le e^{-\lambda n+o(n)}.
\]

## 三点与分母

事实上 \(m_i/n\to1\)。固定任意小的 \(\epsilon>0\)，取 \(\log_2 3\) 的两相邻收敛分数，给出两个整数向量 \((-u,v)\) 组成幺模基，其对数位移 \(-u\log2+v\log3\) 绝对值均小于 \(\epsilon\)。在第一象限中取一点使其对数为 \(\log n-3\epsilon\)，两坐标均趋于无穷。以该基表示，两个系数分别舍入至最近整数得到格点，对数误差至多 \(\epsilon\)。加上各基向量得到另两点，三者都满足要求且对数至少为 \(\log n-5\epsilon\)。由于每个固定基最终可用，得证。Cramer 法则给出整数权重，大小 \(O((\log n)^2)\)。

由[幂和整性](gamma_harmonic_adaptive_zh.md)，对偶数 \(j\le n\)，\(B_j/j\) 分母中的素数 \(\ell\) 满足 \(\ell-1\mid j\)，指数为 \(1+v_\ell(j)\)。若 \(\ell\mid j\) 则 \(\ell(\ell-1)\le n\)，从而 \(\ell\le\lceil\sqrt{n+1}\rceil\)。故 \(D_n\) 足够清除这些分母。它也清除 \(H_{m_i}-1/(2m_i)\) 的分母。由[调和数截断](gamma_bernoulli_trim_pair_zh.md)，三点的误差均至多 \(e^{-(1+\lambda)n+o(n)}\)，而对数项被权重消去。利用素数定理 \(\log D_n=n+o(n)\) 得所述估计。

## 分布判据

取 \(T_n=\lfloor e^{\lambda n}\rfloor\)，令 \(\Delta_n\) 为 \(\{jX_n\},1\le j\le T_n\) 的星差异度，即其经验分布与单位区间均匀分布的分布函数之差的绝对值上确界。则
\[
 \gamma\in\mathbb Q\ \Longrightarrow\
 \|X_n\|\le e^{-\lambda n+o(n)}\quad\text{最终成立},
\]
\[
 \gamma\notin\mathbb Q\ \Longrightarrow\
 \limsup_n\frac{-\log\Delta_n}{n}\ge\lambda/2 .
\]
第一条来自每个固定分母最终整除 \(D_n\)。为使两种情况下的分布直接区分，也可固定任意 \(0<\theta<\lambda\)，换成 \(T_n=\lfloor e^{\theta n}\rfloor\)。此时有理情形的星差异度最终至少 \(1/2-o(1)\)，无理情形的下界改为 \(\theta/2\)。

为证第二条，取 \(0<r<\theta/2\)，其中允许 \(\theta=\lambda\)。若充分大 \(n\) 都有 \(1\le q_n\le e^{rn}\) 满足 \(\|q_n X_n\|\le e^{-(\theta-r)n}\)，则存在整数 \(A_n\) 使
\[
 |q_nD_n\gamma-A_n|\le e^{-(\theta-r)n+o(n)}.
\]
由于 \(D_n\mid D_{n+1}\) 且相邻之比为 \(n^{O(1)}\)，整数
\[
 q_n A_{n+1}-(D_{n+1}/D_n) q_{n+1} A_n
\]
绝对值至多 \(e^{-(\theta-2r)n+o(n)}\)，最终为零。这迫使 \(A_n/(q_nD_n)\) 最终恒定，极限即 \(\gamma\)，矛盾。故有无穷多个 \(n\) 所有频率 \(1\le q\le e^{rn}\) 都满足反向严格不等式。由几何级数求和及 Erdős–Turán 不等式得 \(\Delta_n\ll(1+n)e^{-rn}\)。令 \(r\uparrow\theta/2\) 即得。

尚未证明具体的 Bernoulli 数列有上述分布子列。
