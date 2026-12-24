# 在同一插值阶数分离多个素数的分母

沿用[连续节点](gamma_quantum_dense_zh.md)的记号，对正整数 a 令
\[
 S_N(a)=\sum_i w_i(h_i+h_{ai})-\sum_{i,j} w_iw_j h_{aij}.
\]
它的误差为 \(J_N(1)+J_N(a)-\sum_i w_iJ_N(ai)\)。因为 \(0<J_N(a)\le J_N(1)\)，最后一部分的绝对值和仍至多为 \(\exp(-2N\log N+O(N))\)，所以
\[
 0<\gamma-S_N(a)=\exp(-(\log(1+b^2)+o(1))N)
\]
对全部正整数 a 一致成立。

## 指定一个素数

固定 p，取充分大 N。令 \(d=N\) 若 \(p\nmid N\)，否则 \(d=N-1\)。令 \(p^k\) 为不小于 \(2N^3\) 的最小 p 幂，并取 \(a_p=\lceil p^k/d^2\rceil\)。则 \(a_p=O_p(N)\)，且
\[
 a_p d(d-1)<p^k\le a_p d^2,\qquad a_p N^2<2p^k.
\]
记 \(s=v_p(B_d)\)，它在 \(d=N\) 时为 0，在 \(d=N-1\) 时为 \(v_p(2N)\)。所有 \(B_i\) 满足 \(v_p(B_i)\ge s\)。在后一种情形，若 \(p\mid i\) 则有因子 \(i^{2N}\)，否则由
\[
 \binom{2N}{N-i}=\frac{2N}{N-i}\binom{2N-1}{N-i-1}
\]
即得。

取 \(C=(2N)!/2\)。在 \(p^k C^2 S_N(a_p)\) 中，以 \(p^{2s+1}\) 为模。两组单和有因子 C，故消失。双和中 \(p^k H_{a_pij}\) 模 p 只有达到 \(p^k\) 时才为 1，否则为 0。取 \(i,j\le d\) 时只有 \(i=j=d\) 达到，若有下标超过 d 则该下标为 N 且 \(p\mid N\)，相应 B 的赋值至少为 \(2N\)。校正项 \(p^k B_iB_j/(2a_pij)\) 也消失，因为 \(k-v_p(2a_p)\to\infty\) 且 \(v_p(B_i/i)\ge s\)。从而
\[
 v_p(S_N(a_p))=-k-2v_p(C)+2s .
\]

## 一组凸组合

设 \(\mathcal P\) 为任意非空固定有限素数集。对 \(p\in\mathcal P\) 取
\[
 t_p=\prod_{q\in\mathcal P,\ q\ne p}q^{N^2},\qquad
 T_N=\frac{\sum_{p\in\mathcal P} t_p S_N(a_p)}{\sum_{p\in\mathcal P} t_p}.
\]
在 p 处，分母权重和为单位，分子仅目标项具有最低赋值。因为每个伸缩的下标至多 \(O_{\mathcal P}(N^3)\)，各项赋值均不低于 \(-2v_p(C)-O_{\mathcal P}(\log N)\)。所以
\[
 \log\operatorname{den}(T_N)\ge
 4N\sum_{p\in\mathcal P}\frac{\log p}{p-1}-O_{\mathcal P}(\log N).
\]
甚至可把指数 \(N^2\) 换成 \(\lceil 20\log_2 N\rceil\)，由 \(s\le\log_2(2N)\) 及上述最大下标估计可知仍足够。实误差保持同一指数。仅取 2、3 时系数为 \(4\log 2+2\log3>\log(1+b^2)\)，故分母乘误差趋于无穷。该结论适用于这些特定凸组合。尚未确定原式 \(a=1\) 在一般 N 的分母下界。
