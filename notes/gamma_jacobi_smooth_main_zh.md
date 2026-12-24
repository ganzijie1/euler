# 可同时保留非零首坐标与少于窗口长度的素数对数

取 \(e^{-1/2}<\alpha<\theta<1,\ 1/2<\sigma<1+\log\alpha,\ J=\lfloor N^\theta\rfloor,\ Y=N^\alpha\)。令 \(c=(2\sigma-1)(1-\theta)>0\)。存在整数 \(S>0,A,b_p\)，使
\[
 0<|S\gamma-A+\sum_{p\le Y} b_p\log p|
 \le e^{(-c+o(1))J\log N},
 \quad \log S=o(J\log N),\quad
 \max_p\log(1+|b_p|)=O(J\log N).
\]
对每个充分大的 \(N\) 均成立。下面的证明在选取符号时使用了存在性。

## 实际消失阶

在区间 \([N/4,N/4+J]\) 内取全部光滑整数，起点改用 \(\lfloor N/4\rfloor\)。用[指定素数构造](gamma_jacobi_short_pivot_zh.md)的抽屉估计得到非零整向量 \(z\)，最大坐标为 \(e^{o(J\log N)}\)，使
\[
 Z(X)=\sum_s z_s X^{s-\lfloor N/4\rfloor}
\]
在 1 至少消失 \(\lfloor\sigma J\rfloor\) 阶。取 \(h\) 为实际消失阶，故 \(h\le J\)。令 \(c_s^{(0)}=\binom{s+h-1}h z_s\)。乘数是首项为 \(s^h/h!\) 的多项式，于是
\[
 S_0=\sum c_s^{(0)}=Z^{(h)}(1)/h!\ne0 .
\]
改变符号令其为正。由二项式展开，\(S_0\le(J+1)2^J\max|z_s|\)。同前文用 \(Z/(1-X)^h\) 展开，主项误差绝对值至多 \(e^{(-\sigma(1-\theta)+o(1))J\log N}\)。

## 无须增大首坐标的分母修正

先乘所有 \(q\le2J\) 在 \(\operatorname{lcm}(1,\ldots,N+J)\) 中的完整素数幂之积。其对数 \(O(J)\)。对 \(2J<p\le N\) 的每个素数，加入[指定素数列](gamma_jacobi_short_pivot_zh.md)的一个 \(0,\ldots,p-1\) 倍，使该素数处调和投影为整数。这些列的 \(S\) 全为零，其余分母不变，故得到所需大小的线性式。

若误差恰为零，任选一个 \(p\)，再加入该列的 \(p\) 倍。由于其误差非零，两个选择中至少一个可用，且两者都满足整性和上界。这里的备选修正会改变对数系数。若要求消去所有对数，此法不能直接保证非零性。

