# 在指数积分的有限零点提取 \(X=1\) 的重数

令 \(U(w)=2\operatorname{Ein}(w)-\operatorname{Ein}(w^2)-r\)，\(0<r<\operatorname{Ein}(1)\) 为固定有理数，\(X(w)=1+w/K\)。令非零整数多项式 \(P(U,X)\) 系数绝对值至多 1，\(X\) 次数至多 \(N\)，在 \(w=0\) 消失阶至少为 \(cN\)，\(c>0\) 固定。可除去公共 \(U\) 幂保证 \(P(0,X)\ne0\)。

取 \(K=\lceil\exp(\sqrt{N\log N})\rceil\)。有
\[
 \operatorname{ord}_{X=1}P(0,X)\gg_{c,r}\sqrt{N/\log N}.
\]
不需要 \(\gamma=r\)。

在实区间 \([0,1]\) 上 \(U\) 单调递增，存在唯一零点 \(w_0\in(0,1)\)。沿该线段取固定复邻域使 \(|U|\le\rho<1\)，这是因为 \(\operatorname{Ein}(1)<1\)。复合函数在此模为 \(O_{r}(N+1)\)。原点阶数和有限次三圆比较给出 \(|P(0,1+w_0/K)|\le\exp(-c' N)\)。

记 \(P(0,1+z)=\sum b_j z^j\)，则 \(|b_j|\le (N+1)^{j+1}\)。若首个非零下标 \(j\le\epsilon\sqrt{N/\log N}\)，则后续项总和除以 \((w_0/K)^j\) 至多 \(2(N+1)^{j+2}/K=o(1)\)，而 \(|b_j|\ge1\)。所以该点模至少为 \((w_0/K)^j/2\)，与上界矛盾。

这种辅助多项式可以用[增长第一变量次数的计数](gamma_ein_fourier_zh.md)构造，只需 \(c<\log2/\log\operatorname{den}(r)\)。因此有限零点本身已强迫很大的重数。在无穷远再用 \(\gamma=r\) 的衰减估计时，需要得到比此更强的约束。

## 二元系数约束

写 \(P(u,1+z)=\sum_j A_j(u)z^j\)，令 \(H=\log K\)。存在固定 \(\epsilon>0\) 使
\[
 [u^i] A_j=0\quad
 (0\le i\le\epsilon H,\quad 0\le j\le\epsilon H/\log N).
\]
事实上，有限零点 \(w_0\) 为简单零点。取其局部反函数 \(w(u)\)，在固定闭圆盘 \(|u|\le\rho<1\) 上远离零，且 \(|P(u,1+w(u)/K)|\le e^{-c'N}\)。按 \(j\) 递推，已知前面各项均被 \(u^{\lfloor\epsilon H\rfloor+1}\) 整除。乘以 \((K/w(u))^j\) 后，低阶系数等于
\[
 [u^i]\left(A_j(u)+\sum_{l>j} A_l(u)(w(u)/K)^{l-j}\right).
\]
左边复合函数的相应系数模至多 \(\rho^{-i}\exp(-c'N+jH+O(j))=o(1)\)。后面尾项系数模至多 \(\rho^{-i} O_\rho((N+1)^{j+2}/K)=o(1)\)，因为 \(|A_l|\le(N+1)^{l+1}/(1-\rho)\)。所剩为整数，故为零。
