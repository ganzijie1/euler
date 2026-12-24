# 整数倍伸缩在树函数权重上给出概率分布

记 \(W_k=\sum_{j=1}^k w_j^{(k)} e_j\) 为[树函数部分和](gamma_tree_window_zh.md)的权重行，\(T_de_j=e_{dj}\) 对整数 \(d\ge2\)。存在唯一展开
\[
 T_d W_k=\sum_{m=k}^{dk}a_m W_m,\qquad
 a_m>0,\quad\sum a_m=1 .
\]
所以伸缩后的组合有理、非负且总质量不变。分母仍需另行估计。

## 证明

由[逆变换](gamma_tree_index_zh.md)得
\[
 a_m=\frac m{d^m}\sum_{j=1}^k
 \frac{(-1)^{k-j}}{j!(k-j)!}\,j^{k-m}\prod_{l=1}^{m-1}(dj-l).
\]
对 \(m<k\)，分子多项式的次数为 \(k-1\)，在 \(j=0\) 也为零，故差分消去。对 \(k\le m\le dk\)，写 \(h=\lfloor(m-1)/d\rfloor,\ s=k-h-1\)。取出 \(d\mid l\) 的因子，并核对 \(j!\) 后，需要注意还剩一个 \(1/j\) 因子。

具体地，写 \(I=\{1\le l<m:d\nmid l\}\)，则
\[
 a_m=\frac{m}{d}\frac{\Delta^s F(h+1)}{s!},\qquad
 F(x)=x^{s-1}\prod_{l\in I}(1-l/(dx)).
\]
对 \(x\ge h+1\) 设 \(p_l=l/(dx)\in(0,1)\)。微分的准确表达式为
\[
 F^{(s)}(x)/s!=x^{-1}\Pr\left(\sum_{l\in I}B_l=s\right),
\]
其中 \(B_l\) 为独立的 Bernoulli 随机变量，成功率 \(p_l\)。事实上展开 \(F(x+xz)\)，每个因子为 \((1-p_l)+p_l z/(1+z)\)。若选择第二项的个数为 \(u\)，则对应 \(z^u(1+z)^{s-1-u}\) 中的 \(z^s\) 系数仅在 \(u=s\) 时非零且为 1。因 \(|I|=m-1-h\ge s\)，此概率严格为正。用有限差分的积分表示即得 \(a_m>0\)，总和由质量守恒给出。
