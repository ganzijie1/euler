# 有理线性因子递推的局部连续性

研究笔记，限于分子分母均在有理数域分裂的一阶乘法递推。取 \(p\ge5\)，\(a\in\mathbb Q^\times\)，互异的有理数 \(0<\alpha\le1\) 和有限支撑的整数 \(c_\alpha\)。考虑
\[
 Y_m=a^m\prod_\alpha(\alpha)_m^{c_\alpha},\qquad m\ge0.
\]
一般有理位移避开非正整数时，可先用 \((x+1)_m/(x)_m=(x+m)/x\) 归并到此范围。去掉的有理函数在零点取值 1，保持零点连续性。

**判据**　当且仅当以下两个条件同时成立，任意趋于零的非负整数序列在 \(Y\) 下都趋于 1，极限均按 \(p\) 进拓扑取。

1. 对每个 \(\alpha\in\mathbb Z_p\)，都有 \(c_\alpha=0\)。
2. \(\varepsilon=a\prod_{\alpha\notin\mathbb Z_p}\alpha^{c_\alpha}\in1+p\mathbb Z_p\)。

## 必要性

对整参数（指属于 \(\mathbb Z_p\)）取唯一 \(0\le j<p\) 使 \(\alpha+j\in p\mathbb Z_p\)，置 \(\delta\alpha=(\alpha+j)/p\)。它在固定既约分母的参数上是置换，因为分子模分母乘以 \(p^{-1}\)。从升阶乘中挑出被 \(p\) 整除的因子得
\[
 v_p((\alpha)_{pn})=n+v_p((\delta\alpha)_n).
\]
对其余参数，各因子的赋值恒为 \(v_p(\alpha)\)。置 \(D=\sum_{\alpha\in\mathbb Z_p}c_\alpha\) 和 \(S=v_p(\varepsilon)+D/(p-1)\)，则
\[
 v_p(Y_{p^kn})=p^kn S-\frac{Dn}{p-1}
 +\sum_{\alpha\in\mathbb Z_p} c_\alpha v_p((\delta^k\alpha)_n).
\]
取 \(k\) 趋于无穷且为所有轨道长度的公倍数。固定 \(n\ge1\)，左边最终恒零，故 \(S=0\)。再对 \(n\) 作一次差分得到
\[
 \sum_{\alpha\in\mathbb Z_p}c_\alpha v_p(n+\alpha)=D/(p-1).
\]
让正整数 \(n\) 逐渐靠近任一 \(-\alpha_0\)。其他各项赋值最终固定，故 \(c_{\alpha_0}=0\)。于是 \(\varepsilon\) 为单位，且 \(Y_{p^k}\equiv\varepsilon^{p^k}\equiv\varepsilon\bmod p\)，给出条件 2。

## 充分性及导数

令 \(P_k(m)=\sum_{j=0}^{m-1}j^k\)，按多项式延拓。符合条件的样本由下式插值
\[
 Y_p(s)=\exp_p\left(s\log_p\varepsilon+
 \sum_{\alpha\notin\mathbb Z_p}c_\alpha\sum_{k\ge1}
 \frac{(-1)^{k-1}}{k\alpha^k}P_k(s)\right).
\]
事实上，按第二类 Stirling 数展开 \(j^k\) 后求和，出现的项为整数乘以 \(i!\binom{s}{i+1}\)，其中 \(1\le i\le k\)。故 \(P_k\) 各系数赋值至少 \(-\lfloor\log_p(k+1)\rfloor\)，这里的对数是实数底数对数。加上 \(k-v_p(k)\) 后至少为 1 且趋于无穷，保证闭单位盘上解析收敛。对非负整数逐项还原乘积即证，唯一性来自稠密性。

取 \(B_1=-1/2\) 的 Bernoulli 数约定，由幂和公式 \(P_k'(0)=B_k\)，故
\[
 Y_p'(0)=\log_p\varepsilon+
 \sum_\alpha c_\alpha\sum_{k\ge1}\frac{(-1)^{k-1}B_k}{k\alpha^k}.
\]
特别地，同一个归并后的非平凡乘积若能在无穷多个素数处连续，则所有 \(c_\alpha=0\)，因为每个分母只有有限多个素因子。进一步 \(a\equiv1\bmod p\) 在无穷多个素数成立迫使 \(a=1\)。这排除了用同一个此类非平凡乘积兼顾无穷多个素数的方案，允许随素数改变乘积时仍有空间。

复端取标准 Gamma 商时应用 [有理参数赋值公式](gamma_dwork_rational_zh.md)。若再乘以 \(F(e^{2\pi i s})\)，其中 \(F\) 是代数系数有理函数，\(F(1)=1\)，导数仅增加 \(2\pi i F'(1)\)，对数赋值不变。任意周期亚纯函数没有该保证，因 \(1+t\sin(2\pi s)\) 的导数可以任意指定。


