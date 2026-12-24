# 无限区间上所有阻碍表示的实数

取[变阶序列](gamma_quantum_stair_zh.md)的三行 \(A_j,B_j,D_j\)。写 \(T_j=\sum_{l<2j}(-1)^l l!\)，\(g=eE_1(1)\)。定义
\[
 \mathcal S=\left\{t\in\mathbb R:\sum_{j\ge1}j^5\sum_i\|tB_{j,i}\|_{\mathbb Z}<\infty\right\}.
\]
则有等式
\[
 \mathcal S=\{b-ag:a,b\in\mathbb Q,\ a\gamma\in\mathbb Q,\
                    b-aT_j\in\mathbb Z\text{ 对充分大的 }j\}.
\]

## 递推给出的必要性

取逐分量最近整数行 \(z_j\)，则 \(z_j-tB_j=o(j^{-5})\)。由[显式转移](gamma_quantum_stair_zh.md)，
\(d_j z_{j+1}-z_jP_j\) 是趋零的整数行。故存在固定有理数 a、b、c，使最终 \(z_j=aA_j+bB_j+cD_j\)。此时
\[
 z_j-tB_j=a(A_j+g B_j+\gamma D_j)
 +(b-t-ag)(B_j-D_j/e)
 +(c-a\gamma+(b-t-ag)/e)D_j.
\]
第一行组合趋于零，第二行组合的范数为 \(e^{\sqrt{2j}+o(\sqrt j)}\)，第三行范数为 \(e^{(2+o(1))j\log j}\)。这些来自[叉积公式](gamma_quantum_fastrow_zh.md)及归一化矩阵行列式为单位。故 \(b-t-ag=c-a\gamma=0\)。

由[整数基](gamma_quantum_exactbasis_zh.md)知 \(A_j+T_j B_j+C_jD_j\) 各分量都被 \(M_j\) 整除，\(D_j\) 各分量也被 \(M_j\) 整除。\(C_j\) 的分母整除 \(\operatorname{lcm}(1,\ldots,j)\)，故对固定的有理数 a、c，\(a(A_j+T_j B_j)+cD_j\) 最终为整数行。因 \(B_j\) 本原，余下条件正是 \(b-aT_j\in\mathbb Z\)。反向这些条件保证 z 的整数性，第一行组合的指数衰减保证加权和收敛。

## 有限见证的极限

对[有限检验](gamma_quantum_exclusion_zh.md)中的 \(R(N,K)\)，固定 N，令 K 增大。若存在 \(\delta>0\) 及任意长的区间，各有 \(0<t_K\le1/2\) 达到比值至少 \(\delta\)，则每个聚点都在 \(\mathcal S\) 且严格为正。事实上取任意有限前段的和便可由连续性传递上界 \(t_K/\delta\)。若聚点为 0，固定前段对充分小的 t 满足 \(\|tB_{j,i}\|_{\mathbb Z}=t|B_{j,i}|\)，于是所有前段的 \(\sum j^5\|B_j\|_1\) 都不超过 \(1/\delta\)，矛盾。

因此若 \(\gamma\) 无理，则对每个固定 N 有 \(R(N,K)\to0\)。若 \(\gamma\) 有理，取 \(t=\|g\|_{\mathbb Z}>0\)，则 \(R(N,K)\) 对所有 \(K\ge N\) 的下界随 N 趋于无穷。有限区间上得到的单个见证并不能说明它可延长到无穷。

## 有限区间的有理逼近

假设存在 \(0<t\le1/2\) 使
\[
 \sum_{j=N}^K j^5\sum_i\|tB_{j,i}\|_{\mathbb Z}\le t/100.
\]
因为 \(h(j)\le j\)，由[显式矩阵](gamma_quantum_stair_zh.md)的最高齐次项，\(\max|P_{j,rs}|\le(8+o(1))j^5\)，而 \(d_j\le j^2\)。因此充分大 N 时最近整数行满足 \(d_j z_{j+1}=z_j P_j\)，且
\[
 (a,b,c)=z_N H_N^{-1}=z_K H_K^{-1}
 \qquad(H_j=\operatorname{adj}F_j(1)).
\]
这是由任意一端唯一恢复的有理三元组。由 \(H_j^{-1}=-F_j(1)/M_j\)，记 \(L_N=\operatorname{lcm}(1,\ldots,N)\)，则
\[
 M_N a,\ M_N b,\ M_N L_N c\in\mathbb Z.
\]
从首端第一列得 \(|a|\le t\exp((\sqrt2+o(1))\sqrt N)\)。从末端用 \(\ker\ell\) 内两个向量 \((-g,1,0),(-\gamma,0,1)\) 得
\[
 |b-t-ag|+|c-a\gamma|\le t\exp(-\sqrt{2K}+O(\log K)).
\]
若 \(\sqrt{2K}\ge(1+\epsilon)N\log N\)，则 \(a=0\) 会迫使 \(c=0\)，进而 \(z_N=b B_N\) 使 b 为整数，与 \(0<t\le1/2\) 及相对误差界矛盾。于是 \(q=M_NL_N a\ne0,\ p=M_NL_N c\) 满足
\[
 \log|q|\le(1+o(1))N\log N,\qquad
 \log|q\gamma-p|\le (1+o(1))N\log N-\sqrt{2K}+O(\log K)
\]
（允许误差为零）。若 \(K\ge(2+\epsilon)N^2\log^2N\)，则既约的 \(p/q\) 必为 \(\gamma\) 的连分数收敛分数或等于 \(\gamma\)，因为误差小于 \(1/(2q^2)\)。这一推导也说明见证的恢复依赖于端点取整，而非计算 \(\gamma\) 的小数位。

