# 稀疏且高度至多八次的定阈值判据

取充分大的固定常数 \(C\)。在 \(N\equiv3\bmod6\) 的奇节点窗口 \((N/7,N]\) 上，要求
\[
 w_n\in\mathbb Z,\quad \#\operatorname{supp}w\le CN/\log N,\quad
 |w_n|\le N^8,\quad \prod n^{w_n}=3,\quad F(w)\in\mathbb Z .
\]
则 \(\gamma\) 无理等价于无穷多个窗口中存在这样的列使
\[
 Q(w)=\sum_{i,j}w_iw_j/(i+j)^2\le1 .
\]
事实上无理情形沿某子列 \(Q(w)\ll1/\log N\)，有理情形所有可行列都满足 \(Q(w)\gg_\gamma N^2/\log^2 N\)。

## 必要的误差

令 \(s=\sum w_n,\ a=F(w),\ W(x)=\sum w_ne^{-nx},\ g(x)=\tfrac12\coth(x/2)-1/x\)。有
\[
 |s\gamma+\log3-a|=\left|\int_0^\infty W(x)g(x)\,dx\right|
 \ll (\log N/N)\sqrt{Q(w)}+N^{-10}.
\]
用 \(x=200\log N/N\) 分开，前段用 \(g(x)\ll x\) 和 Cauchy–Schwarz，后段用 \(N^9e^{-Nx/7}\)。若 \(\gamma=u/v\) 有理，左侧至少是 \(\|v\log3\|/v>0\)。

## 两个实列

取首个窗口奇节点 \(A\)，取 \(K=\lfloor c\log N\rfloor\)，其中 \(c>0\) 为充分小的固定数，\(h=\lfloor N/(20K)\rfloor,\ z=e^{-2hx}\)。所有下述多项式列对应 \(A+2hj,\ 0\le j\le K\)，三倍后仍在窗口内。令 \(T_3[n]=[3n]\)。

第一列 \(E=e^{-Ax}Q_*(z)\) 采用[端点多项式](gamma_bernoulli_oddendpoint_zh.md)，质量为一。它满足
\[
 \sqrt{Q(E)}\ll1/(NK),\quad \int |E|g\,dx\ll1/(NK)^2 .
\]
在 \(hx\le1\) 用 \(Q_*(z)\ll(1+K\sqrt{hx})^{-6}\) 换元即可，其余部分用 \(O(K^{-6})e^{-Ax}\)。

第二列为
\[
 P=e^{-Ax}\sum_{j=1}^K\frac{(A/(2h))_j}{j!}(1-z)^j,\qquad V=(T_3-1)P .
\]
这里上升阶乘从 \(A/(2h)\) 开始。\(P\) 质量为零，且 \(0\le P\le1\)。因 \(A/(2h)\asymp K\)，两个多项式的系数绝对值和皆为 \(e^{O(K)}\)，选 \(c\) 使其不超过 \(N\)。于是
\[
 \sqrt{Q(V)}\ll K/N,\qquad
 F(V)=\int P(x)(g(x)-g(x/3)/3)\,dx\gg (K/N)^2 .
\]
前式由 \(P\le\min(1,e^{O(K)-Ax})\) 得到。对后式，在 \([\lambda K/N,2\lambda K/N]\) 取充分小的固定 \(\lambda>0\)。计入 \(j=0\) 时完整负二项分布的平均下标为 \((A/(2h))(e^{2hx}-1)\le K/4\)，故前 \(K+1\) 项之和至少 \(3/4\)，而零次项趋零。括号与 \(x\) 同阶。伸缩差 \(V\) 的质量和各素数赋值全为零。

## 整数化

假设 \(\gamma\) 无理。沿其收敛分数 \(p/q\)，取 \(N\sim q\sqrt{\log q}\)，并选 \(0\le s<q\) 及整数 \(a\) 使 \(|s\gamma+\log3-a|\le3/(2q)\)，见[固定乘积判据](gamma_bernoulli_oddcoset_zh.md)。令 \(L=3^j\) 是首个不小于 \(A\) 的三次幂。先取
\[
 W_0=s[L]+(1-js)(T_3-1)E.
\]
其质量为 \(s\)，乘积的赋值符合要求，范数为 \(O((1+s)/N)\)，调和项与 \(a\) 相差 \(O(1/q)\)，后者由第一列的绝对积分界得到。加上 \((a-F(W_0))V/F(V)\) 后，所得范数至多
\[
 O\left(\frac{1+s}{N}+\frac{N}{qK}\right)=O(1/\sqrt{\log N}).
\]

合并 \(T_3-1\) 内部的实列，其质量 \(1-js\) 是整数。按节点顺序将各前缀和舍入为最近整数，再取相邻差。质量不变，分部求和表明指数和误差至多 \(e^{-Ax}\)，故范数变化 \(O(1/N)\)，调和项变化 \(O(N^{-2})\)。节点高度为 \(O(N^4)\)。余量属于 \(J^{-1}\mathbb Z\)，用[稀疏整数修正](gamma_bernoulli_oddsparserepair_zh.md)的一般目标结论，取 \(k=2\)，再付出 \(O(1/N)\) 范数和 \(N^{7+o(1)}\) 高度。所有目标均满足。

这个归约给出了有限窗口内只需整数和有理数的检验。无条件构造无穷多组 \(Q\le1\) 的列仍是缺口，上面的构造依赖 \(\gamma\) 有无穷多个收敛分数。

## 有限证书

[搜索](verify_gamma_bernoulli_oddsparsecoset.py)用格基约化寻找候选列。[19 组整数权重](gamma_bernoulli_oddsparsecoset.json)可用[独立检查程序](check_gamma_bernoulli_oddsparsecoset.py)核验。该程序只用标准库，把 \(F\) 和 \(Q\) 的分母分别扩到 \(L=\operatorname{lcm}(1,\dots,2N)\) 和 \(L^2\) 后作整数比较。每组都满足 \(\#\operatorname{supp}w\cdot\operatorname{bitlength}(N)\le3N\)，该数值常数只用于样本核验。求解器没有给出最小性证明。

| \(N\) | 非零权重数 | \(s\) | \(a\) | \(Q\) 近似值 |
|---|---|---|---|---|
| 39 | 11 | 12 | 8 | 0.782468 |
| 87 | 25 | 5 | 4 | 0.052002 |
| 147 | 44 | 31 | 19 | 0.059433 |
| 243 | 74 | 57 | 34 | 0.044743 |
| 387 | 121 | 57 | 34 | 0.017113 |
