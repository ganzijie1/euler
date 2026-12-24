# 调和数整数输出的最小加权代价

令 \(h_j=H_j-1/(2j)\)。对整数 \(A,B\)，考虑有限支集整数向量 \(w\)，要求
\[
 \sum w_j=A,\quad \sum w_j\log j=0,\quad \sum w_j h_j=B.
\]
对任意起点 \(M\ge1\)，有
\[
 \boxed{\inf_{\operatorname{supp}w\subset[M,\infty)}\sum_j |w_j|/j^2=12|B-A\gamma|.}
\]
更定量地，对任意 \(N\ge2\)，可用区间 \([N,6N^4]\) 达到上界
\[
 12|B-A\gamma|(1+O(N^{-2}))+O(|A|/N^2+\log N/N).
\]
所有隐常数绝对。这个等式也适用于有理的 \(B\)，只需取 \(N^3\ge\operatorname{den}(B)\)。

## 实数误差

由 Binet 公式，
\[
 R_j=\log j+\gamma-h_j=2\int_0^\infty
 \frac{t\,dt}{(j^2+t^2)(e^{2\pi t}-1)}
 \in (1/(12j^2)-1/(120j^4),1/(12j^2)).
\]
故 \(B-A\gamma=-\sum w_jR_j\) 给出下界。初始向量取
\(v=A(2e_N-e_{N^2})\)，记 \(h(v)=\sum v_jh_j\)。再取
\(z=e_N-2e_{N^2}+e_{N^3}\)，两者的对数和皆为零，后者质量为零。
由上述界 \(h(z)<0\)，且 \(h(z)=-(1+O(N^{-2}))/(12N^2)\)。
将 \((B-h(v))/h(z)\) 取最近整数 \(k\)，于是
\[
 \delta=B-h(v+kz)=O(N^{-2}),\qquad
 \|v+kz\|:=\sum |v_j+kz_j|/j^2
 \le12|B-A\gamma|(1+O(N^{-2}))+O((1+|A|)/N^2).
\]
这里的取整只用有理数。

## 逐层消去分母

置 \(U_j=e_{2j}-e_j,\ V_j=U_j-U_{j+1}\)。直接相减有
\[
 h(V_j)=1/D_j,\qquad D_j=4j(j+1)(2j+1).
\]
\(V_j\) 质量、对数和均为零，且 \(\|V_j\|\le5/(2j^2)\)。
取 \(L=\lceil\log_2 N^3\rceil\)，按层依次列出
\[
 2^\ell N\le j<2^\ell(N+1),\qquad 0\le\ell\le L.
\]
末层有至少 \(N^3\) 个连续整数，故全部 \(D_j\) 的最小公倍数是 \(2\operatorname{lcm}(1,\ldots,N^3)\) 的倍数，涵盖 \(\delta\) 的分母。最大坐标至多 \(2^{L+1}(N+1)\le6N^4\)。

设加入 \(D_j\) 前的最小公倍数为 \(P\)，增量因子为 \(r_j=D_j/\gcd(P,D_j)\)。非根节点 \(j=2i,2i+1\) 均满足
\(D_j\mid 2(2j+1)D_i\)，故 \(r_j\le 2(2j+1)\)。
逆序处理，当前余数写作 \(t/(Pr_j)\)。选
\[
 u_j(Pr_j/D_j)\equiv t\pmod {r_j},\qquad |u_j|\le r_j/2.
\]
系数与模数互素。减去 \(u_j/D_j\) 后分母整除 \(P\)。最后根系数
\(u_N=D_N(\delta-\sum_{j\ne N}u_j/D_j)\) 为整数。
每层有 \(2^\ell\) 项，从而
\[
 \sum_{j\ne N}|u_j|/D_j\ll\sum_{\ell\ge1}2^{-\ell}/N^2,\quad
 |u_N|\ll N,\quad
 \sum_j\|u_j V_j\|\ll (1+L)/N .
\]
故 \(w=v+kz+\sum u_jV_j\) 满足全部条件。令 \(N\to\infty\) 即得下确界。

## 对无理性问题的意义

\(\gamma\) 无理当且仅当能找到两组输出行列式为 1 且代价同时任意小的向量。无理时取相邻连分数收敛分数，再用上界。有理时若分母为 \(q\)，每个代价小于 \(12/q\) 的输出必在同一直线上。构造能廉价消除有理余数，选择两组独立且实误差小的输出仍有待解决。

## 独立核算

[精确分数脚本](../check_gamma_tree_projection.py)对 \(2\le N\le9\) 和
\((A,B)=(0,1),(7,4),(-26,-15),(3,2/7)\) 共 32 组数据，从最终权重重新计算调和数与各个素因子的赋值和，均符合要求。
