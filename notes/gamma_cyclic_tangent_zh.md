# 有限循环覆盖的一阶信息和 Gamma 权重

令 \(N=\ell^n\) 及 \(C_N=\langle g:g^N=1\rangle\)，在整群环中取 \(T=g-1\)。固定 \(d,m\ge1\)，将 \(g\) 送至 \(1+X\)，目标为 \((\mathbb Z/\ell^m)[X]/X^{d+1}\)。此环映射存在当且仅当
\[
 n\ge m+\lfloor\log_\ell d\rfloor.
\]
确实，对 \(1\le j\le N\) 有 \(v_\ell\binom Nj=n-v_\ell j\)，因为 \(\binom{N-1}{j-1}\) 为单位。若 \(d\ge N\)，第 \(N\) 项已使其不可能。故每个固定阶都可以先沿 \(n\) 增加再沿 \(m\) 取极限得到整的幂零方向。

在一次商中 \(g^a\) 映到 \(1+aX\)，分圆作用 \(g\mapsto g^{\chi_\ell}\) 在系数上给出 \(1\oplus\chi_\ell\)，仍有不变的常数截面。若使用 \(\mathbb G_m\) 上代数端点 \(z\) 的开根纤维并选择相容标记，则根编号按
\(a\mapsto\chi_\ell a+\kappa_z\) 变换。在质量与一阶矩上这给出真实的 Kummer 扩张。后一个仿射作用在自由模上使用，不要求保持群环乘法。单纯的齐次作用并没有产生这个平移项。

## 控制 Gamma 取样误差的尺度

令 \(\mu_n=\sum_{j=0}^{N-1}w_j[g^j]\) 为整系数向量，质量为零，一阶矩为 1，记
\[
 L_n=N\sum_j w_j\log\Gamma(1+j/N),\quad
 D_n=\max_{w_j\ne0}j,\quad B_n=\sum|w_j|.
\]
若 \(D_n=o(N)\) 且 \(B_nD_n^2=o(N)\)，则 \(L_n\to-\gamma\)，由二阶 Taylor 余项即得。对 \(\ell\nmid A\) 的每个固定 \(A\)，[权重导子](gamma_weight_fourier_zh.md)给出 \(\partial_A L_n=1\) 对充分大的 \(n\) 成立。此处导子结论采用前文的预印本假设。

即使 \(B_n\) 一致有界，\(D_n=O(\sqrt N)\) 已容许任意实极限。取
\[
 \mu_n=[g]-[1]+s([g^{2b_n}]-2[g^{b_n}]+[1]),
 \quad s\in\{-1,1\},\qquad b_n/\sqrt N\to t\ge0 .
\]
可令 \(b_n\) 为最接近 \(t\sqrt N\) 的 \(\ell^{\lfloor n/4\rfloor}\) 的倍数。则
\[
 L_n\longrightarrow-\gamma+s\,t^2\zeta(2).
\]
各层的一阶矩完全不变，投到任意固定低层的整个向量最终都等于 \([g]-[1]\)，且各个固定 \(\partial_A L_n\) 最终仍为 1。这说明固定层信息与这些权重不能单独区分实极限。

## 要求逐层相容

若改为严格要求相邻层的投影 \(\mu_{n+1}\mapsto\mu_n\)，且 \(D_n=o(N)\)，则最终所有系数固定。因为 \(D_{n+1}<\ell^n\) 最终成立，投影没有折叠。相邻层哪怕只要求模 \(\ell^{m_n}\) 相容，只要 \(m_n\to\infty\) 且 \(B_n\) 有界，也给出同一结论。最简单的固定向量 \([g]-[1]\) 的实极限确实是 \(-\gamma\)，其齐次 Galois 作用在一次商上仍分裂。
