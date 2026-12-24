# 正有理尺度上各阶矩的维数公式

采用[联合独立性](gamma_dwork_mzv_zh.md)与[奇数 ζ 值独立性](gamma_iterated_rank_zh.md)的预印本前提。固定互异素数 \(p_1,\ldots,p_d\)，令 \(L_j=\log p_j\)，\(g_k=\Gamma^{(k)}(1)\)。令 \(V_N\) 为有理数域上线性张成的空间，生成元为
\[
 M_{a,n}=a\int_0^\infty e^{-ax}\log^n x\,dx,\qquad
 0\le n\le N,\quad a=\prod_{i=1}^d p_i^{m_i},\quad m_i\in\mathbb Z.
\]
则存在一个与 \(N\) 无关的 \(\delta\in\{1,2,\ldots\}\cup\{\infty\}\)，使
\[
 \dim_{\mathbb Q} V_N=\binom{N+d+1}{d+1}-\binom{N-\delta+d}{d}.
\]
当 \(N<\delta\) 时后一项取零。且 \(\delta=1\) 当且仅当
\(\gamma\in\mathbb Q+\sum_i\mathbb Q L_i\)。

## 插值与关系模

将积分变量换成 \(ax\)，得 \(M_{a,n}=\sum_{k=0}^n\binom nk g_k(-m\cdot L)^{n-k}\)。作为 \(m\) 的多项式，各系数是非零有理数倍的 \(g_k L^\alpha\)，其中 \(k+|\alpha|=n\)。在整数网格 \(0\le m_i\le n\) 上插值即可恢复。因此全部 \(g_k L^\alpha\)（\(k+|\alpha|\le N\)）张成 \(V_N\)。

在 \(E=\mathbb Q(L_1,\ldots,L_d)\) 上，\(g_k\) 的有限线性关系空间至多一维。[单点消元证明](gamma_iterated_rank_zh.md)可把代数数域换成 \(E\) 的代数闭包，因为 \(\pi\) 和奇数 ζ 值在该域上仍代数独立。若没有关系取 \(\delta=\infty\)。否则在 \(R=\mathbb Q[L_1,\ldots,L_d]\) 中取一组无公共非单位因子的系数 \(A_k\)，使 \(\sum_k A_k g_k=0\)。所有多项式系数关系必为它的多项式倍数，因既约分母必须整除每个 \(A_k\)。设
\[
 \delta=\max_{A_k\ne0}(k+\deg A_k).
\]
乘以非零多项式 \(D\) 增加的次数恰为 \(\deg D\)。故所有次数限制下的关系由次数至多 \(N-\delta\) 的多项式一一参数化。计数即得公式。次数一的关系只能是 \(g_1=-\gamma\) 与常数和各 \(L_j\) 的有理线性组合。

## 一阶判据与高阶判据

固定任意 \(N\ge1\)。分别只用 2 的幂和 3 的幂，得两个空间 \(V_N(2),V_N(3)\)。若 \(\gamma\) 有理，两空间维数都为
\[
 \binom{N+2}{2}-N.
\]
若 \(\gamma\) 无理，至少一个空间维数严格更大。因为 \(\gamma=c+d\log2=e+f\log3\) 且 \(c,d,e,f\) 有理时，必有 \(d=f=0\)。后一个判断只需指数函数对非零代数数取超越值，以及素因数分解唯一性。

若假定 \(\gamma=c\in\mathbb Q\)，上面的整个关系模由 \(g_1+cg_0\) 生成。因此所有积分关系先在各尺度上展开，再将 \(g_1\) 替换为 \(-c g_0\)，剩下的系数逐项为零。要证明无理性，需独立证明上述两个空间至少一个维数突破该下界，或找到一条替换后对每个有理 \(c\) 都不恒为零的实际关系。
