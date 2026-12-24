# 在光滑节点上显式实现调和投影 1

沿用[加宽区间的投影](gamma_jacobi_index_wide_zh.md)。以下直接构造有理 \(z_s\)，满足全部矩和对数条件、\(S=0,A=1\)，且
\[
 \log\max |z_s|\le h\log(N/h)+O(h),\qquad
 \log\operatorname{lcm}_s\operatorname{den}z_s=O(h).
\]
事实上可取所有 \(c_s\) 为整数。取 \(D\) 为不超过 \(N/(100h)\) 的最大二次幂，\(m=2(h+D)\)，\(F(t)=\prod_{i=0}^{m-1}(2t+i)\)。取 \(t_j=D(v+j)\)，\(0\le j<m\)，从 \(N/8\) 开始，故 \(v=N/(8D)\) 为整数。记 \(\ell_j\) 为节点 \(0,\ldots,m-1\) 上的 Lagrange 基多项式。

定义作用于节点函数的差
\[
 B_g(t)=g(2t+2D)-g(t+D)-g(2t)+g(t).
\]
令
\[
 u_j=-\frac{F(t_j)}{(m-1)!}
 \sum_{\substack{0\le i<m\\ 2D\mid i}}
 \binom{m-1}{i}\ell_j(-i/(2D)-v),\qquad
 \sum c_s g(s)=\sum_j u_j B_g(t_j).
\]
各节点均为 \(1000h\) 光滑数。取 \(g=1,\log s\) 或任一素数赋值函数，差恒为零。

若 \(g(s)=P(s)/G(s)\)，\(\deg P<h\)，则 \(B_g\) 是真分式，分母整除 \(F\)，且所有位于 \(D\mathbb Z\) 中的极点的留数和为零。若 \(g(s)=H_{s-1}\)，差为
\[
 \sum_{i=0}^{2D-1}\frac1{2t+i}-\sum_{i=0}^{D-1}\frac1{t+i}.
\]
它在 \(D\mathbb Z\) 中只有 0 处的留数 \(-1/2\)。由 \(FB_g\) 的插值公式，\(\sum u_jB_g(t_j)\) 恰为上述留数和的 \(-2\) 倍，故 \(z_s=c_s h!/G(s)\) 满足矩条件且 \(A=1\)。

## 系数界

取值点 \(-i/(2D)-v\) 都是整数，且为 \(O(h)\)，所以 \(\ell_j\) 在这些点的值为整数且绝对值为 \(e^{O(h)}\)。又 \(F(t_j)/(m-1)!=m\binom{2t_j+m-1}m\) 为整数。因此 \(c_s\in\mathbb Z\)，且 \(\log\max|c_s|\le 2h\log(N/h)+O(h)\)，因为 \(D\log N=o(h)\)。每个 \(G(s)/h!\ge\exp(h\log(N/h)-O(h))\)，得所述实数界。

对每个奇素数 \(p\)，若 \(p^a>m\)，则 \(G(s)\) 中模 \(p^a\) 的倍数均可对应到 \(F(t_j)\) 中的倍数，因 \(s=t_j,t_j+D,2t_j,2t_j+2D\) 四种情况下相应线性因子或其二倍均被包括。对 \(p^a\le m\)，阶乘消去后的每一层损失至多 1。对 2 也有相同的倍数包含关系。故每个 \(z_s\) 分母整除 \(\operatorname{lcm}(1,\ldots,m)\)，即得共同分母界。

