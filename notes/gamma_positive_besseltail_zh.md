# 消去欧拉常数后的无穷区间积分族

对有理数 \(r\ge1\)，定义
\[
 T_r=\int_1^\infty e^{-(r+1/r)x}I_0(2x)\frac{dx}x,\qquad
 S_r=\int_1^\infty e^{-rx}\frac{dx}x,\quad D_r=T_r-S_r .
\]
记 \(K=\overline{\mathbb Q}(e,I_0(2),I_1(2),A_m(1):m\in\mathbb Q^\times)\)，用[联合独立性推导](gamma_positive_besselind_zh.md)中的记号。则全部 \(D_r\) 在 K 上代数独立。

## 计算

由圆周平均公式，\(T_r\) 是 \(E_1(\lambda)\) 在
\(\lambda=r+r^{-1}-2\cos\theta\) 上的平均。即使 \(r=1\)，也只有可积的对数奇性。由于
\[
 \lambda=r|1-e^{i\theta}/r|^2,\qquad
 \mathrm{avg}_\theta\log\lambda=\log r,
\]
其中第二式可用对数幂级数及 \(r\downarrow1\) 时可积控制得到。由 [Hardy 恒等式及指数积分的展开](https://arxiv.org/abs/2511.01849)，或由直接求导及零点常数，
\[
 T_r=-\gamma-\log r-H_{-r-1/r}(1),\qquad
 S_r=-\gamma-\log r-A_{-r}(1).
\]
相减得 \(D_r=A_{-r}(1)-H_{-r-1/r}(1)\)。下标 \(r+1/r\) 在指定区间单射，故结论成立。对 \(r\ge2\)，还有 \(D_r>0\)，因为 \(\log I_0(2x)\) 由 Hölder 不等式为凸函数，在零点为零，且 \(I_0(2)>2\)，故对 \(x\ge1\)，\(I_0(2x)> e^{x/r}\)。

## 只保留 Bessel 尾项

选取乘法独立的有理数 \(q_1,\ldots,q_s>1\)，取 \(r=\prod q_j^{m_j}\ge1\)，允许整数指数。对所有不同于 \(1,q_1,\ldots,q_s\) 的这些 r，
\[
 T_r-\sum_j m_j T_{q_j}+\left(\sum_j m_j-1\right)T_1
\]
在 K 上联合代数独立。的确，所有对数和 \(\gamma\) 均抵消，且每个 r 对应的 H 只在自身表达式出现。因此对于全部 T，去掉至多 \(s+1\) 项便在 K 上代数独立。证明最后一句时对任意有限集合加入基准项，得到超越次数至少为总数减 \(s+1\)，再取极大独立子族即可。

若 \(\gamma\) 代数，则可将 \(s+1\) 改为 s，因不再需要消去常数项。尤其这时 \(T_1\) 在 K 上超越。若能证明 \(T_1\) 在 K 上代数，就能排除 \(\gamma\) 代数。当前没有这种代数关系，积分身份本身只给出 \(T_1=-\gamma-H_{-2}(1)\)。
