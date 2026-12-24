# 正负节点配对时允许的极限偏移

置 \(B_n=\operatorname{lcm}(1,\ldots,2n)\)，以下在第 \(n\) 层简记 \(B=B_n\)。取整数向量 \(c_{n,j}\)，满足 \(\sum_{j=1}^n |c_{n,j}|\le B^{1+o(1)}\)。令
\[
 A_n=\prod_{j=1}^n\left(\frac{B+j}{B-j}\right)^{c_{n,j}},\qquad
 \epsilon_n=\frac{(n!)^2}{(2n+1)B^{2n}}.
\]
若存在固定实数 \(t\) 满足 \(\log A_n=t+O(\epsilon_n)\) 对所有充分大的 \(n\) 成立，则
\[
 t\in\mathbb Z,\qquad c_{n,j}=tB_n w_{n,j}
\]
对所有充分大的 \(n\) 成立。每个整数 \(t\) 均可实现。

## 连续两层

令 \(r_n=2\sum j c_{n,j}/B_n\)。Taylor 余项给出 \(|r_n-t|\le B_n^{-2+o(1)}\)。由于 \(B_n\mid B_{n+1}\) 且 \(B_{n+1}/B_n\le(2n+1)(2n+2)\)，相邻两项之差为 \(1/B_{n+1}\) 的整数倍，最终只能为零。因此 \(t\) 有理，且最终 \(r_n=t\)。

## 同一层的奇次矩

写 \(t=a/d\)，\(d>0\)，置 \(z_j=d c_{n,j}-aB_n w_{n,j}\)。由[对称插值](gamma_fredholm_centered_zh.md)去掉各个 \(\zeta(2k+1)\) 因子的同一计算，
\[
 \sum_{j=1}^n B_n w_{n,j}\log\frac{B+j}{B-j}
 =1+(-1)^{n-1}\epsilon_n(1+o(1)).
\]
故 \(z\) 的一次矩为零，且对应的对数和为 \(O_t(\epsilon_n)\)。若 \(z\ne0\)，取首个非零奇次矩的次数 \(k\le2n-1\)。按[整数矩整除](gamma_fredholm_centered_minimum_zh.md)，首项绝对值至少为 \(2(k-1)!/B^k\)。高次项与首项的绝对值比至多
\[
 O\!\left(B^{-1+o(1)} n^2 e^n\right)=o(1).
\]
而 \((2n-2)!/B^{2n-1}\gg \epsilon_n B\) 对充分大 \(n\) 成立，矛盾。所以 \(z=0\)。

由[最小公分母](gamma_fredholm_centered_zh.md)，向量 \(B_n w_{n,j}\) 的最大公因子为 1。事实上任何公共素因子都整除一次矩的两倍 \(B_n\)，从而可将公分母再缩小。故 \(t\) 为整数。前述插值公式同时证明充分性。

## 与欧拉常数的联系

这些有理修正保持全部分圆权重。若 \(\log(A_nP_n)=b+O(\epsilon_n)\)，则 \(b-\gamma\in\mathbb Z\)，且最终只有上述一条指数向量。特别地，\(0<b<1\) 时只能有 \(b=\gamma\) 且 \(A_n=1\)。这个结论需要全序列的相邻层和比单独指定误差对数量级更精确的容差，仍未判定 \(b\) 是否可能为有理数。
