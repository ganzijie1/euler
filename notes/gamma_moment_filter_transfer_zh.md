# 任意整函数缩放的整段分母至少按二次指数增长

取[整函数权重定理](gamma_moment_filter_general_zh.md)中的 \(F\)，令
\[
 Z_j(F)=-2-\frac1{P_{2j}(0)}
 \sum_{k=1}^j[t^{2k}]P_{2j}(t)\,m_k F(4^{-k}).
\]
假定全部 \(Z_j(F)\) 有理，则有
\[
 \log\operatorname{lcm}_{j\le n}\operatorname{den} Z_j(F)\gg_F n^2
\]
对充分大的 \(n\) 成立。

事实上由[单位下三角变换](gamma_moment_infinite_lcm_zh.md)，所有 \(F(4^{-k})\) 有理，且每个 \(m_k F(4^{-k})\) 的分母均整除该最小公分母。取 \(N=\lfloor n/2\rfloor,\ s=N\)，在 \([N,2N]\) 上使用行列式下界，至少一项的分母对数为 \(\gg_F n^2\)。乘入 \(m_k\) 至多损失 \(O(n\log n)\)，证明完毕。

此外，
\[
 \sum_{k=N}^{2N}\log\operatorname{den}(m_k F(4^{-k}))\gg_F N^3.
\]
因为将该区间的分母从小到大排列，对前半数用同一定理，故后半数的对数都有二次下界。第二式针对求和前的矩值。不能由第一式单独推出每个 \(Z_j(F)\) 的最简分母都很大。
