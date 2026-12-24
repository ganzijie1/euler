# 从第 3N 阶开始，分母条件不再增加

沿用[有限区间的有理三元组](gamma_quantum_witness_zh.md)。两种变阶序列都满足
\[
 \sum_{j\ge N}H_j\mathbb Z^3=\sum_{j=N}^{3N-1}H_j\mathbb Z^3.
\]
这里 H 为伴随矩阵。特别地，只要某个有理行 \(z=(a,b,c)\) 在 \(N\le j<3N\) 的每一阶都满足 \(zH_j\in\mathbb Z^3\)，它在余下所有阶也都满足。后续对实数误差的要求仍会加强。

## 单阶格和包含

记 \(C_j=2\mathcal H_j+\mathcal H_{h(j)}\)，\(M_j=(j!)^2/h(j)!\)，\(T_j=\sum_{l<2j}(-1)^ll!\)。由[精确基](gamma_quantum_exactbasis_zh.md)，有
\[
 H_j\mathbb Z^3=\{(M_js-T_j v-C_j M_j t,\ v,\ M_j t)^\top:s,v,t\in\mathbb Z\}.
\]
因为 \(H_j^{-1}=-F_j/M_j\)，第三列减去 \(C_j\) 倍第一列后 \(F_j\) 的行生成 \((1,T_j,0),(0,M_j,0),(0,0,1)\)。对 \(j\ge N\)，\(T_j-T_N\) 被 \((2N)!\) 整除，故被 \(M_N\) 整除。

取 \(j\ge3N\)。对任意素数幂 \(p^l\le j\)，若 \(p^l>N\) 则
\(\lfloor j/p^l\rfloor-2\lfloor N/p^l\rfloor\ge1\)，否则差至少为 \(\lfloor N/p^l\rfloor\ge1\)。求和得
\[
 (N!)^2\operatorname{lcm}(1,\ldots,j)\mid j!.
\]
故 \(M_j\) 和 \((C_j-C_N)M_j\) 均被 \(M_N\) 整除，得到 \(H_j\mathbb Z^3\subset H_N\mathbb Z^3\)。

## 逐素数约束

取任一素数 p，在 \(N\le j<3N\) 内选 \(i\) 使 \(m_i=v_p(M_i)\) 最小。记
\[
 r_p=\min\left(m_i,\min_{N\le j<3N}
 (v_p(M_j)+v_p(C_j-C_i))\right).
\]
以 \(v_p(0)=+\infty\) 约定，则有理行在每一阶的 p 整条件等价于
\[
 v_p(b-aT_N)\ge0,\qquad v_p(a)\ge-r_p,\qquad
 v_p(c-aC_i)\ge-m_i.
\]
事实上逐阶的条件为 \(M_ja,\ b-aT_j,\ M_j(c-aC_j)\) 都 p 整。中间项只需检查第 N 阶。最后一项在第 i 阶成立时，可从各项减去 \(M_j(c-aC_i)\) 得到其余约束。

因此延长搜索超过 \(3N\) 时可以固定同一个二维格，只更新实数处的二次型。
