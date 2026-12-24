# 带符号的整数值原函数积分恰好填满一个有理数格

设 \(d\ge1\)，令 \(Q\) 遍历次数至多 \(d\) 且 \(Q(-j^2)\) 对整数 \(j\) 都取整数值的多项式。采用[原函数积分](gamma_pollaczek_primitive_zh.md)的记号，则
\[
 \left\{\mathcal L(Q')\right\}=\frac1{M_d}\mathbb Z,\qquad
 M_d=2\operatorname{lcm}(1,\ldots,2d+1).
\]
每个绝对值不超过 1 的格点都有中心阶乘基下系数为 \(O(d^2)\) 的代表元。

## 证明

取[中心阶乘](gamma_bernoulli_derivative_zh.md) \(C_j\)，有
\[
 (-1)^j C_j(-x^2)=\binom{x+j}{2j}+\binom{x+j-1}{2j}.
\]
它们在 \(x=0,\ldots,d\) 处与常数 1 形成对角元为单位的三角矩阵，故给出整数基。积分为 \(1/b_j\)，其中 \(b_j=2j(2j+1)\binom{2j}j\)。由原函数分母上界知 \(b_j\mid M_d\)。

对奇素数幂 \(p^a\le2d+1\)，取 \(j=(p^a-1)/2\)，有 \(p^a\mid b_j\)。对最大的二次幂 \(2^a\le2d+1\)，取 \(j=2^{a-1}\)，中心二项式为偶数，故 \(2^{a+1}\mid b_j\)。这证明 \(\operatorname{lcm}_{j\le d} b_j=M_d\)。用整数计算在 \(1\le d\le4096\) 逐阶验证了该恒等式。

给定格点 \(y\)，从 \(j=d\) 倒推到 2。在第 \(j\) 步取整数 \(u_j\) 使 \(y-u_j/b_j\) 属于前一级格，并用这个差更新 \(y\)。因 \(1/b_j\) 生成两级格的商，可取 \(|u_j|\le M_j/(2M_{j-1})\le j(2j+1)\)。级数 \(\sum j(2j+1)/b_j\) 收敛，故最后 \(u_1=12y\) 有界。

## 对逼近的含义

因此带符号误差的最优值恰为
\[
 \min_Q|bG(m)-\mathcal L(Q')|
 =\frac{\|M_dbG(m)\|_{\mathbb R/\mathbb Z}}{M_d}.
\]
取 \(m=2^s\)，若 \(\gamma=A/B\) 为有理数且 \(d\) 充分大并满足 \(2d+1\ge m\)，对整数 \(b\) 即有
\[
 \|M_dbG(m)\|_{\mathbb R/\mathbb Z}=\|M_dbs\log 2\|_{\mathbb R/\mathbb Z}.
\]
故在有理性假设下，这个最优值完全由一个对数的有理逼近决定。单凭允许正负抵消不能保证达到比格距更高的精度。
