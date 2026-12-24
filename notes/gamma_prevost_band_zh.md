# 跨层算子在短倍率区间的共同分母

取非空素数集 \(S\)，\(Q=\prod_{p\in S}p\)，令 \(r\) 为最小的不属于 \(S\) 的素数。记 \(A(d)\) 为[跨层算子](gamma_prevost_sieve_zh.md)的有理部分。选有理权重 \(w_d\)，支撑在整数区间 \(D\le d\le U\)，总权重为 1，公分母为 \(B\)。

凡素数 \(l\) 满足
\[
 \max(UQ/r,\sqrt{UQ},\max S)<l<DQ,\qquad l\nmid B ,
\]
都有
\[
 v_l\Big(\sum_d w_d A(d)\Big)=-1 .
\]
因为在每一层的互素和中 \(l\) 都出现，且仅出现一次。任何更大的倍数 \(hl<dQ\) 均需 \(1<h<r\)，这与 \((h,Q)=1\) 矛盾。乘 \(l\) 后总和模 \(l\) 等于 \(Q/\varphi(Q)\)，是单位。

当 \(S\) 递增覆盖全部素数，\(U/D=o(r)\)，\(\log B=o(DQ)\)，由素数定理即有
\[
 \log\operatorname{den}\left(\sum_d w_d A(d)\right)\ge (1-o(1))DQ.
\]
这里 \(\sqrt{UQ}=o(DQ)\)，因为 \(r=O(\log Q)\)。该结论没有限制权重绝对值及使用的层数。它也适用于对数项全部消去时的有理输出。

## 顺向与逆向

[固定对数的构造](gamma_prevost_fixedclass_zh.md)中也可用 \(d/p\) 代替 \(pd\)，相应系数取 \(m+p/(p-1)-e_p\)。实际使用 \(T_S(d)\) 的系数变为 \(1-\sum_{p\in S}(m+p/(p-1)-e_p)\)。令 \(S\) 含所有 \(p\le P\)，\(d=Q^m,\ m\to\infty\)。所有层仍是整数，实端按需逼近，逐处估计只多损失一阶。对任意固定 \(0<\delta<1\)，素数 \(\delta dQ<l<dQ\) 对应的模 \(l\) 残数为 \(Q/\varphi(Q)\) 乘
\[
 1-\sum_{\substack{p\in S\\dQ/p<l}}(m+p/(p-1)-e_p).
\]
若有端点相等，可略去。括号乘 \(\varphi(Q)\) 后是非零整数，大小至多 \(O_z(Q|S|(m+1))=o(l)\)。因此逆向公式分母对数渐近于 \(dQ\)，比顺向公式少了因子 \(P\)。

