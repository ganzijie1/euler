# 单条候选快衰减方向的截断分母

设 \(c<\log2\) 为任意固定有理数，令
\[
 G_c=e^x(\operatorname{Ein}(x)-c)=\sum_{k\ge0}(H_k-c)x^k/k!.
\]
记 \(C_N\) 为使 \(Q\in\mathbb Z[x]\) 且 \(QG_c\) 到 N 次的系数均为整数时最小的正 \(Q(0)\)。则
\[
 \log C_N=\tfrac12 N\log N+O_c(N\sqrt{\log N}).
\]
取 \(c=\gamma\) 的使用前提是有理性假设。由于 \(\gamma<\log2\)，这一假设下主项与区间内其他有理参数相同。这里仅讨论去掉对数后的解析部分。

## 相邻矩阵的非消失

写 \(d_k=(H_k-c)/k!\)。考虑 n 行 n 列矩阵 \(T=(d_{k-j})\)，行标 \(n\le k\le2n-1\)，列标 \(0\le j<n\)。若 T 有核，取非零实向量 \(q\)，令 \(f(t)=\sum q_j t^{\underline j}\)，则
\[
 f'(k)=(H_k-c)f(k).
\]
在节点 \(t_i=n+i,\ 0\le i<n\) 上的 Lagrange 微分矩阵对角为 \(H_i-H_{n-1-i}\)，非对角为 \(w_j/(w_i(t_i-t_j))\)，其中 \(w_i=1/\prod_{j\ne i}(t_i-t_j)\)。以 \(\operatorname{diag}(w_i)\) 共轭后非对角反对称。故取实二次型得
\[
 \sum_i(H_{n+i}-H_i+H_{n-1-i}-c)w_i^2 f(t_i)^2=0 .
\]
括号为正，因为 \(H_{n+i}-H_i\ge H_{2n-1}-H_{n-1}>\log2\)。故 f 全零，矛盾。

## 格的指数

令 \(M=(d_{i-j})_{0\le i,j\le N}\)，负下标取零。合格 Q 的系数格指数为 \(I_N=\prod_{k=0}^N C_k\)，见[逐次消元](gamma_ein_horizontal_exact_zh.md)。其对偶格由单位行和 M 的行生成，故 \(I_N\) 为 M 所有子式的分母最小公倍数。具体地，取公共分母 B 后，整数行格 \([BI,BM]\) 的满阶子式最大公因数为 \(B^{N+1}/I_N\)，按行向量约定这里将两矩阵上下叠放。

取 \(n=\lfloor(N+1)/2\rfloor\)。上面的 T 是其中一个子式，行列式非零。每个排列的下标之和为 \(n^2\)，由阶乘的对数凸性，
\[
 0<|\det T|\le n!(H_{2n}+|c|)^n/(n!)^n .
\]
故 \(\log I_N\ge N^2\log N/4-O_c(N^2)\)。

另一方面，任一 l 阶子式的每个非零排列下标之和为同一个 S，且 \(S\le l(N+1-l)\)。阶乘分母乘积整除 \(S!\)，更精确地对每个 \(p\le N\) 赋值至多 \(S/(p-1)\)。调和数及 c 额外引入的公分母至多 \((\operatorname{den}(c)\operatorname{lcm}(1,\dots,N))^{N+1}\)。由 \(\sum_{p\le N}\log p/(p-1)=\log N+O(1)\)（将 Legendre 公式对 \(N!\) 求和即得），得到
\[
 \log I_N=N^2\log N/4+O_c(N^2).
\]
最后用 \(C_k\mid C_{k+1}\)，取长度 \(N/\sqrt{\log N}\) 的前后差商，即得结论。

## 大素数处的精确值

固定正整数 a。当 \(p\) 充分大且 \(\lfloor N/p\rfloor=a\) 时，
\[
 v_p(C_N)=\lfloor a/2\rfloor+1+\mathbf1_{a=1}.
\]
对有理参数 c 的依赖只需排除分母素因子。由[降阶](gamma_ein_horizontal_prime_zh.md)，乘以整单位 A 并去掉整项 B 后，等价于要求
\(p^{-1}Q e^y(\operatorname{Ein}(y)-\lambda)\) 整，其中 \(y=-x^p/p,\ \lambda=p(b+c)\in p\mathbb Z_p\)。取 \(Q=\sum c_i y^i\) 即可，\(v_p(c_i)\ge i\)。写 \(d_j(\lambda)=(H_j-\lambda)/j!\)，负下标取零，则
\[
 \sum_i c_i d_{k-i}(\lambda)\equiv0\pmod {p^{k+1}}\quad(0\le k\le a).
\]

设 \(h=\min v_p(c_i)\le a\)。约去 \(p^h\) 后模 p，得到列 \(0\le i\le h\)，行 \(h\le k\le a\) 的矩阵 \(d_{k-i}(0)\) 有非平凡核。若 \(h=0\)，用 \(k=1\) 排除。若 \(1\le h\le a/2\)，取行 h 至 \(2h\) 构成方阵。将上文微分矩阵证明的节点换成 \(h,\ldots,2h\)，各对角差 \(H_{h+i}-H_i+H_{h-i}\) 仍严格为正，故该方阵在有理数上非奇异，在充分大的 p 处仍非奇异。这证明 \(h>a/2\)。

当 \(a=2m+1,\ h=m+1\) 时，方程的行 h 至 a 和列 1 至 h 构成同一类型的方阵，起点变为 \(h-1\)。若 \(m\ge1\)，仍非奇异，故可让 \(c_0=p^h\)，解出其他 \(c_i\in p^h\mathbb Z_p\)，令这些行精确为零。当 \(a=2m,\ h=m+1\) 时，用列 1 至 m，行 h 至 a，形成起点 m、大小 m 的方阵，仍由原证明可逆。若 \(a=1\)，条件直接给出 \(p^2\mid c_0\)，且可取 \(Q=p^2\)。

由此对任一固定 M，在 \(N/(M+1)<p\le N\) 上有精确公式。这里并未得到固定 M 之外的统一误差，不能直接由此推导线性项。

[独立整数格计算](check_gamma_ein_horizontal_single.py)在 \(2\le N\le45\) 上取 \(c=0,1/2,3/5,-3/2\)。排除 c 的分母素数，在奇素数 \(p\le N<p^2\) 上共 1024 次检查全部相符。计算中先核验所需小矩阵模 p 可逆，再对照原始卷积矩阵的整格。
