# Binet 逼近的小分母例外必须相隔多远

沿用[素数首项公式](gamma_pollaczek_prime_zh.md)。可取以下任何一种参数规则，第二种的常数对 \(m\) 一致。

1. \(m_s=s-1\)。
2. 在整段中保持同一正整数 \(m_s=m\asymp N\)。

对奇数 \(s\) 写 \(b_s=(\log\operatorname{den}R_{s,m_s})/(s\log s)\)。固定 \(0<\theta<1\)，\(B=\min(1/2,1-\theta)\)。对任意固定个数 \(t\) 及 \([N,N+N^\theta]\) 中任意互异奇数 \(s_1,\ldots,s_t\)，
\[
 \sum_{i=1}^t b_{s_i}\ge (t-1)B-o(1).
\]
特别地，对任意固定 \(C>0\)，充分大的每个这样的区间至多有一阶满足 \(\operatorname{den}R_{s,m_s}\le e^{Cs}\)。当 \(\theta=1/2\) 时，对任意固定 \(\eta>0\)，每个区间中 \(b_s<1/2-\eta\) 的阶数只有 \(O_\eta(1)\) 个，故在 \([X,2X]\) 中共 \(O_\eta(\sqrt X)\) 个。

## 证明

固定小量 \(\epsilon>0\)，设 \(\alpha=\max(1/2,\theta)+\epsilon,\ \beta=1-\epsilon\)，取
\[
 N^\alpha<p\le N^\beta,\qquad \epsilon<\{N/p\}<1/2-\epsilon.
\]
由[素数倒数分布](gamma_pollaczek_reciprocal_zh.md)，这些素数的总权重 \(\sum(\log p)/p\) 为
\[
 ((1/2-2\epsilon)(\beta-\alpha)+o(1))\log N.
\]
每个素数对应的 \(k=\lfloor s_i/p\rfloor\) 与 \(i\) 无关，\(j_i=s_i-kp\) 满足 \(2\le j_i,\ k+j_i\le(p-1)/2\)。第一种规则自动有 \(p\nmid m_{s_i}\)，第二种可去掉整除 \(m\) 的素数，其权重至多 \(O(N^{-\alpha}\log N)\)。

若 \(s_l=s_i+h\) 且 \(h>0\)，两阶同时首项消失的素数总权重为 \(O(N^{\theta-\alpha}\log N)\)。第一种规则直接用[二维留数的行列式界](gamma_pollaczek_diagonal_zh.md)。第二种规则用[固定参数递推](gamma_pollaczek_density_zh.md)得 \(p\mid T_h(s_i)\)，此处将 \(x=2m\) 代入。递推各项为正，且 \(\log T_h(s_i)\ll(h+1)\log N\)，故有同样估计。

去掉所有成对共同消失的素数后，每个剩余素数至少对 \(t-1\) 个阶数贡献 \((2k+1)\log p\)。由于 \((2k+1)/s_i=2/p+O(1/N)\)，求和归一化后取下极限，再令 \(\epsilon\) 趋零即得结论。取 \(t=2\) 得间距界，取 \(t\eta>1/2\) 得计数界。

[正余项的误差](gamma_pollaczek_optimal_zh.md)满足 \(-\log|G(m_s)-R_{s,m_s}|\asymp s\)。因此凡有 \(\operatorname{den}R_{s,m_s}\,|G(m_s)-R_{s,m_s}|<1\) 的阶数都受到该间距界约束。结论允许孤立的极端约分，尤其不能据此排除 \(s=2^a+1\) 的全部下标。
