# 共享 \(n-1\) 个节点时自选权重的限制

从 \(1,\ldots,4n\) 等概率抽取 \(n-1\) 个节点下标组成 \(J\)。对 \(i\notin J\) 记 \(S_i=S_{J\cup\{i\}}\)，沿用[固定四倍范围](gamma_bt_fixed_zh.md)的端点和插值。设 \(H_n=o(n^2)\) 非负，允许在看到所有数据后选择任意整数向量 \(c\)，满足 \(\sum|c_i|\le e^{H_n}\)。写
\[
 b_c=\sum c_i,\quad A_c=\sum c_iS_i,\quad C=3\log(4)/\pi^2 .
\]
给定任意 \(\varepsilon>0\)，以下两个结论以趋于 1 的概率同时对所有这些向量成立。

1. 若 \(b_c=0,\ A_c\ne0\)，则 \(\log\operatorname{den}A_c\ge(C-\varepsilon)n^2\)。
2. 若 \(b_c A_{c'}-b_{c'} A_c\ne0\)，则
\[
 \log\operatorname{den} A_c+\log\operatorname{den} A_{c'}
 \ge (C-\varepsilon)n^2.
\]
特别地，若输出分母限制在 \(e^{o(n^2)}\) 内，所有非零输出只有一个可能的比值 \(A_c/b_c\)。

## 差分的公共因子

记 \(P_J(z)=\prod_{j\in J}(z-j^{-2})\)，并写
\[
 T(F)=LF(0)-\sum_{k\ge1}\frac{[z^k]F}{M^{2k}(1-4^{-k})},
 \qquad M=2^L.
\]
每个插值多项式都形如 \(R_J+t_iP_J\)，其中 \(t_i\) 为加入第 \(i\) 点后的最高次系数。因而
\[
 S_i=h_M-T(R_J)-t_iT(P_J).
\]
由[阶乘界](gamma_bt_average_zh.md)，全部 \(t_i\) 有对数为 \(O(n\log n)\) 的共同分母，绝对值也至多为 \(e^{O(n\log n)}\)，后者由 Lagrange 公式中每个整数差因子绝对值至少为 1 得到。

对 \(p>8n\) 整除 \(Q_n\)，\(T(P_J)\) 失去任一层 \(p\) 的充要条件是 \(\mathcal L(P_J)=0\bmod p\)。由[删点计数](gamma_bt_fixed_zh.md)，这一概率至多 \(1/(3(d+1))\)。故以趋于 1 的概率，
\[
 \log\operatorname{den}T(P_J)\ge(C-\varepsilon/2)n^2 .
\]
这里使用 \(d>\log_4(8n)\)、小素数总权重估计及 Markov 不等式。

在此单一事件上，若 \(b_c=0\)，则 \(A_c=-T(P_J)\sum c_it_i\)。后一因子非零时，其最简分子的对数至多 \(H_n+O(n\log n)\)，故能消去的分母有限，得到第一式。对 \(b_cc'-b_{c'}c\) 同样推导，系数绝对值和至多 \(2e^{2H_n}\)，其输出分母整除两原分母之积，从而得到第二式。

这一限制仍容许某个非零总权重产生唯一的小分母比值。它也未处理各列只共享少量节点的情形。
