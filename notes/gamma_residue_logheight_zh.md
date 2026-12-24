# 由公分母读出最高对数次数

设非零 \(Z\) 满足[有限 Laurent 对数类](gamma_residue_logclass_zh.md)的全部条件。写出其实际最高次数 \(d\)，令
\[
 Z(1-z)=\sum_{m\ge0} a_m z^m,\qquad D_n=\operatorname{lcm}_{0\le m\le n}\operatorname{den}(a_m).
\]
则
\[
 \boxed{\log D_n=(H_d+o(1))n},\qquad H_d=\sum_{k=1}^d1/k .
\]
约定 \(H_0=0\)。此式依赖有限对数表达式的假设。

## 下界

记 \(L=\log(1-z)\)，取固定 \(b\ge0\) 清除所有 \(A_i(1-z)\) 在 0 的极点，令
\[
 F(z,Y)=z^b\sum_{i=0}^d A_i(1-z)Y^i,\qquad
 G_k(z)=\frac{1}{k!}\partial_Y^k F(z,L).
\]
除有限个素数外，\(F\) 的幂级数系数均为 \(p\) 整数。对 \(1\le k\le d\)，\(G_k\) 非零，这由 \(\log(1-z)\) 绕 1 的无限多个分支得到。记其首个非零项为 \(g_k z^{j_k}\)。

取充分大的素数 \(p\)。次数不超过 \(kp+j_k<(k+1)p<p^2\) 时，\(L\) 的系数至多含一层分母 \(p\)，且仅在正的 \(p\) 倍数出现。要在 \(F(z,L)\) 的 \(kp+j_k\) 次项中取得 \(k\) 层，恰好要选出 \(k\) 个 \(-z^p/p\)，其余因子的总次数为 \(j_k<p\)。因而
\[
 p^k[z^{kp+j_k}]F(z,L)\equiv(-1)^kg_k\pmod p.
\]
右边在充分大素数处非零，故 \(n\ge kp+j_k-b\) 时 \(v_p(D_n)\ge k\)。对各层分别使用素数定理，便得下界 \(nH_d+o(n)\)。

## 上界

对所有充分大素数，在 \(F(z,L)\) 的次数不超过 \(n+b\) 的任一乘积中，若 \(r\) 个对数因子的下标被 \(p^a\) 整除，必有 \(rp^a\le n+b\)。据此
\[
 v_p(D_n)\le
 \sum_{a\ge1}\min\{d,\lfloor(n+b)/p^a\rfloor\}.
\]
乘以 \(\log p\) 后求和，得到 \(\sum_{k=1}^d\psi((n+b)/k)\)，其中 \(\psi\) 为第二 Chebyshev 函数。固定的有限个例外素数各自仅贡献 \(o(n)\)，因为 \(Z(1-z)\) 在相应开单位圆盘解析。素数定理给出匹配上界。

## 对积分的限制

在这个函数类内，公分母指数率严格低于 1 时，积分一定有理。严格低于 \(3/2\) 时，积分一定属于 \(\mathbb Q+\mathbb Q\pi^2\)。[一次对数的构造](gamma_residue_pi_zh.md)说明后一种平移确实可达。这里的指数率指 \(\limsup n^{-1}\log D_n\)。这些结论作用于无新增极点的修正项，不能直接用于有单位根极点的原核。
