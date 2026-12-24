# 次数接近最优时的支撑和同余层分母

设 \(P=\sum_{j=1}^N w_j x^{j-1}\) 为[非负整数证书](gamma_prevost_degree_zh.md)，\(s=P(1)>0,\ g=s\gamma-b\in(0,1]\)，\(s/g\to\infty\)，并满足
\[
 N^2g\le B s\log(s/g)
\]
其中 \(B\) 固定。则
\[
 \#\{j:w_j\ne0\}\gg_B N,\qquad C_P\gg_B N
\]
其中 \(C_P\) 是[加权同余类](gamma_prevost_weighted_trace_zh.md)中定义的分母增长率。

## 峰值和幂次

令 \(M=\max_{[1/2,1]}P\)。取依赖 \(B\) 的充分大常数 \(D\)。在 \(1-x\le D/N^2\) 内用区间 \([1/2,1]\) 上的 Markov 界 \(|P'|\le4N^2M\)，其余部分用 \(\int P\le 2g\)。于是
\[
 s\ge b\ge s\log(N^2/D)-2gN^2/D-4DM .
\]
由[次数下界](gamma_prevost_gauss_zh.md)得 \(M\gg_B s\log(s/g)\gg_B N^2g\)。另一方面全区间最大值为 \(O(N^2g)\)，故 \(\int P^2\ll N^2g^2\)。

设非零下标集合为 \(I\)，\(u\in[1/2,1]\) 为取到 \(M\) 之处。对 \(P(ux)\) 应用端点评价
\[
 M^2\le\left(\sum_{j\in I}(2j-1)\right)\int_0^1 P(ux)^2dx.
\]
这是因为 Gram 矩阵 \(G_{ij}=1/(i+j-1)\) 满足 \(\mathbf1^\top G^{-1}\mathbf1=\sum_{j\in I}(2j-1)\)。取 \(c=G^{-1}\mathbf1\)，比较
\[
 1-\sum_{j\in I}\frac{c_j}{z+j-1}=\prod_{j\in I}\frac{z-j}{z+j-1}
\]
在无穷远处的一阶项即可。于是 \(|I|\gg_B N\)。
## 大素数的贡献

取充分小的固定 \(\delta=\delta(B)>0\)，则至少 \(c_BN\) 个 \(j>\delta N+1\) 的 \(w_j\ne0\)。对 \(W(y)=\sum_{j>y}w_j\)，每个这样的跳点两侧至少一个单位区间上非零。因此 \(W\) 在 \([\delta N,N]\) 上的非零集长度为 \(\gg_B N\)。由
\[
 W(y)=\sum_{k\ge1}\frac{\mu(k)}k T_P(ky)
\]
在非断点处成立，且右边只用 \(k\le1/\delta\)，便得 \(T_P\) 在同一区间上的非零集长度为 \(\gg_B N\)。这证明了 \(C_P\) 的下界。

还有一致的变动层版本。若 \(N\to\infty,\ d/N\to\infty\)，则
\[
 \log\operatorname{den}(R_d(P))\gg_B Nd .
\]
事实上记 \(X=Nd\)，在 \([\delta X,X]\) 上 \(T_P(y/d)\) 非零集长度 \(\gg_B X\)，由 \(O_B(N)\) 个区间组成。取 \(\theta=1/3\)，则 \(NX^\theta=o(X)\)。按[稀疏分母证明](gamma_prevost_sparse_zh.md)引用的短区间素数定理，落在这些区间的素数对数和 \(\gg_B X\)。分割时保留全部常值断点，忽略端点的贡献至多 \(O_B(N\log X)=o(X)\)。

在每个常值段，乘上固定整数 \({\rm lcm}(1,\ldots,\lfloor1/\delta\rfloor)\) 后非零值的对数高度为 \(O_B(N)\)。这是因为 \(\|P\|_\infty\ll N^2g\ll N^2\)，幂系数至多指数增长。因而全部段上可能被约掉的素数总对数为 \(O_B(N^2)=o(X)\)。再忽略整除 \(d\) 的素数，按前文同余式得证。
## 层数平均

在 \(D\le d\le2D\) 上，只要 \(D/\sqrt N\to\infty\)，上述分母下界便在除去 \(o(D)\) 个层数后成立。事实上固定 \(P\) 看整段 \(d\)，取短区间指数 \(\theta=1/4\)，有 \(N(ND)^\theta=o(ND)\)。所以未扣除约分前每层都有 \(\gg_B ND\) 的候选素数对数和。

对一个常值段只需考虑整除该非零常值分子的素数 \(p\)。因段长有上界（保留全部整数断点），且 \(p/d\ge\delta N\)，固定 \(p\) 落在该段的层数至多 \(O_B(1+D/N)\)。故所有层被约分的总对数至多 \(O_B(N^2+ND)=o(ND^2)\)。分母下界由此得出。

## 与误差的比较

对任意非负 \(P\)，当 \(d\gg\log(N+2)\) 时，
\[
 g-I_{d,0}(P)\gg \frac{g}{N^2d^2}.
\]
由[实测度](gamma_prevost_weighted_trace_zh.md)只取 \(k=d\) 一项，用 \(u=-\log x\)。在 \(x\le c/N^2\) 和 \(1-x\le c/N^2\) 的两端，由全区间最大值 \(O(N^2g)\)，取小绝对常数 \(c\) 可使总面积少于 \(g/2\)。剩余区间 \(c/N^2\le u\ll\log(N+2)\)，直接代入积分即得。这里假定 \(J(P)=g>0\)。因 \(s\ge1\) 和次数下界给出 \(g\gg1/N^2\)，在以上分母下界适用的层数上，乘上有理部分的既约分母后，实端误差反而趋于无穷。



