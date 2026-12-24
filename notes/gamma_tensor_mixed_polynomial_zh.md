# 单截断的多项式权重判据

研究草稿。设 \(n=2^k\)，\(d\) 为最接近 \(n^{1/3}\) 的奇数，\(0<\epsilon<1/10\) 固定。仍用[配平原始分数](gamma_tensor_balanced_zh.md) \(A_d\)，但改用以下混合差分作修正。每次取 \(a,b\in I=[n,(1+\epsilon)n]\cap\mathbb Z\)，分子剩余 \(k-1\) 个形状记为 \(N_i\)，分母 \(k\) 个形状记为 \(z_i\)。对给定参数组 \(s\) 定义
\[
 G_s(a,b)=\sum_{j=1}^d c_j(s)u_j(a)u_j(b),\qquad
 c_j(s)=\frac{(-1)^j}{j}\binom dj j!
 \frac{\prod_i\binom{N_i+j-1}j}{\prod_i\binom{z_i-1}j},
 \quad u_j(a)=\binom{a+j-1}{j-1}.
\]
从原层 \(N_i=n,z_i=2n\) 出发，取下列三条路径经过的全部层。

1. 依次把每个 \(z_i\) 改成 \(2n+1\)，终点记作 \(s_0\)。
2. 从原层依次把每个 \(N_i\) 改成 \(n+1\)，终点记作 \(s_1\)。
3. 从原层把前两个 \(z_i\) 同步增加到 \(2n+d+1\)，每次先改第一个再改第二个，每次只增加一。

给定固定 \(p\in\mathbb Z,q\in\mathbb Z_{>0}\)。设 \(V\) 为满足
\[
 p=q A_d+\sum_{s,a,b}w_{sab}G_s(a,b)
\]
的最小整数权重一范数。下面推导
\[
 p=q\gamma\ \Longrightarrow\ V=O(n^5),\qquad
 p\ne q\gamma\ \Longrightarrow\
 \log V=(-\log(2\epsilon+\epsilon^2)+o(1))d .
\]

## 可解与小关系

每一层的整数张成包含 \(c_1(s)\)，见[取值矩阵](gamma_tensor_mixed_lattice_zh.md)。在 \(s_0\) 处它是 \(-d/n^2\)。对奇素数 \(\ell\le d\)，在第三条路径上取前两个 \(z_i-1\) 相等且为 \(\ell^{\lfloor\log_\ell d\rfloor}\) 的倍数。因 \(n\) 是二的幂，这一层 \(c_1\) 的赋值至多为 \(-\lfloor\log_\ell d\rfloor\)。故整数张成覆盖 \(1/\operatorname{lcm}(1,\ldots,d)\)，且原层覆盖 \(A_d-H_d\)。因此所有整数对都有解。

记 \(L_a=(a+1)\Delta_a\)。每一层先用[常系数递推](gamma_tensor_mixed_short_zh.md)及 \(L_a-L_b\) 将公共解限制为对角形式。因为 \(d^2\log n=o(|I|)\)，取常系数递推时甚至可用二元盒子 \(\{0,1\}^{H+1}\)，得到系数 \(0,\pm1\) 的非零递推。若从 \(s\) 到 \(s'\) 只把形状 \(N_i\) 或 \(z_i\) 加一，相应方程分别为
\[
 N_iG_{s'}=(N_i+1+L_a)G_s,\qquad
 z_iG_{s'}=(z_i-1-L_a)G_s.
\]
这些式子把每个对角系数传送到所有层，公共解仅需在一层决定。

## 两个终点间的关系

直接相除得
\[
 c_{j+1}(s_0)=-j(d-j)\frac{n^{k-1}}{(2n)^k} c_j(s_1)
 =-\frac{j(d-j)}{n^2}c_j(s_1).
\]
这里用了 \(2^k=n\)。因此
\[
 n^2\nabla_a\nabla_b G_{s_0}+
 (1+L_a)(d-1-L_a)G_{s_1}=0.
\]
这条关系逐项确定下一个对角系数，在 \(j=d\) 处终止。故所有网格关系的公共解只有一维。

各关系行的一范数均为 \(O(n^2)\)，总变量数 \(O((k+d)n^2)\)。由[整数舍入](gamma_tensor_mixed_lattice_zh.md)，若 \(M=\max |G_s(a,b)|\)，则
\[
 |p-qA_d|/M\le V\le |p-qA_d|/M+O(n^{13/3}).
\]
还可只计首端和末端关系的个数。常系数和相邻层关系范数为 \(O(n)\)，终点关系只有 \(O(n^2)\) 条，故总损失为 \(O(n^4)\)。

所有层的确定性尺度都在 \([1-o(1),(1+\epsilon)^2+o(1)]\)。同[实数估计](gamma_tensor_mixed_critical_height_zh.md)，
\[
 \log M=(\log(2\epsilon+\epsilon^2)+o(1))d,\qquad
 |A_d-\gamma|=\exp(-\omega(d)).
\]
这证明了开头的判据，有理情形还可取 \(V=O(n^4)\)。

[有理算术检验](verify_gamma_tensor_layers.py)对六组尺度检查了形状递推、两个终点的相邻列等式和首列最大公因数。
