# 逐层整系数修正方形网格的小素数分母

设 \(R_N\) 为[方形网格](gamma_grid_block_zh.md)的逼近。记 \(a_i^{(n)}=w_i/D_n\)，
\[
 B_{n,m}=\sum_{i,j} a_i^{(n)} a_j^{(m)} h_{ij},\qquad
 Z_{L,T}=B_{L,L}-2B_{L,T}+B_{T,T}.
\]
对固定 \(\delta>0\)，可选整数 \(t_{L,T}\)，使
\[
 Y=R_N+\sum_{1\le T<L\le N}t_{L,T}Z_{L,T},\quad
 |Y-R_N|\le e^{-c_\delta N\log N},\quad
 \sum_{p\le N} v_p(\operatorname{den}Y)\log p
 \le(8/15+\delta)N\log N
\]
对充分大的 \(N\) 成立。所有修正都没有超出原调和数下标范围。这里对大于 \(N\) 的分母素数仍只知道其乘积整除 \(\prod_{N<p\le N^2}p\)。

## 局部覆盖

固定很小的 \(h>0\)，在每个尺度 \(X\) 用 \(T=\lfloor(1-4h)X\rfloor,\ (1-h)X<L\le X\)。用[矩形实误差估计](euler-mascheroni-exponential-period.md#L22793)得
\[
 |Z_{L,T}|\le\exp(-2T\log T+O(T)).
\]
尺度只取有限个 \(X\asymp N\)。令 \(S\) 为下列开区间内部的素数，各指数端点向内缩小固定 \(\epsilon>0\)
\[
 (N^{2/3},N),\quad (N^{1/2},N^{8/15}),\quad
 (N^{1/(k+1)},N^{1/k}),\quad 2\le k\le K .
\]
在每个尺度删除[单阶](gamma_grid_block_zh.md)和[相邻两阶](gamma_grid_pair_zh.md)估计中的例外素数，取剩余集合的交。第二段用[首次跨越](gamma_grid_corner_zh.md)。固定比例的尺度变化可将 \(\epsilon\) 替换成 \(\epsilon/2\)，各段的例外素数总权重 \(\sum\log p/p=o(1)\)。故
\[
 \sum_{p\in S}\frac{\log p}{p-1}
 \ge(13/15-1/(K+1)-O(K\epsilon))\log N-o(\log N).
\]

在任一尺度，对每个 \(p\in S\) 均有某个 \(L\) 满足
\[
 -v_p(R_L)\ge4(1-h)X/(p-1)-O(\log N).
\]
这是因为前述证明能在任意固定比例的末段找到 \(L\)，用阶乘的实际赋值 \(2v_p(D_L)\) 估计。由调和数分母和阶乘上界，\(B_{L,T}\) 的极点阶至多 \(2(L+T)/(p-1)+O(\log N)\)，\(B_{T,T}\) 及 \(R_L+B_{L,L}\) 的极点阶也不超过这个界。由于 \(X/p\gg N^\epsilon\)，上式中的大极点只能来自 \(B_{L,L}\)，故也由 \(Z_{L,T}\) 保留。特别地，每个素数在这一层所有修正项中的最大极点阶 \(e_p(X)\) 满足
\[
 (4-5h)X/(p-1)\le e_p(X)\le(4+h)X/(p-1).
\]
## 同时降低各点的阶

取 \(h=1/100\)，\(X_j=N(1-4h)^j\)，直到 \(X_J\le \eta N\)，其中 \(\eta>0\) 固定。由上下界，\(e_p(X_j)\) 随 \(j\) 严格下降。起点 \(R_N\) 的极点阶不超过 \(e_p(N)\)，因为 \(R_N+Z_{N,T}\) 的极点阶至多为 \(2(N+T)/(p-1)+O(\log N)\)，小于 \(e_p(N)\)。

在第 \(j\) 层，设当前有理数 \(Y_j\) 的极点阶均不超过 \(e_p=e_p(X_j)\)。为每个 \(p\) 选一个达到 \(e_p\) 的 \(Z_{L,T}\)。用中国剩余定理选整数线性组合 \(W_j\)，使系数向量模每个 \(p\) 都是该位置的单位向量。系数可限制在 \(0\) 至 \(\prod_{p\in S}p\) 之间，故对数代价 \(O(N)\)。这样 \(v_p(W_j)=-e_p\) 同时成立。

取 \(t_j\) 满足所有同余
\[
 t_j\equiv-Y_j/W_j\pmod {p^{e_p-e_p(X_{j+1})}},
 \qquad Y_{j+1}=Y_j+t_jW_j .
\]
按最小非负代表取值，有
\[
 \log(1+t_j)\le
 \big[4+h-(4-5h)(1-4h)\big] X_j
 \sum_{p\in S}\frac{\log p}{p-1}+O(1)
 \le (22h+o(1))X_j\log N.
\]
而 \(2(1-4h)>22h\)，故每层增量至多 \(e^{-X_j\log N}\)。层数与 \(N\) 无关，所有修正的总和满足所需实界。

最后 \(S\) 内的代价至多 \((4+h)\eta N(\log N+O(1))\)。其余 \(p\le N\) 用 \(((2N)!)^2\) 的对应部分估计，再加入调和数和半单位项的 \(O(N)\) 对数代价。取 \(K\) 足够大，\(\epsilon,\eta\) 足够小，结论成立。对 \(N<p\le2N\) 的素数，还要计入阶乘项。因此开头关于大素数的乘积界仅指不同的分母素数，其完整分母另有至多 \(e^{O(N)}\) 的阶乘代价。


