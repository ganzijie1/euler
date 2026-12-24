# 最小公分母强制局部值模素数消失

令 \(d\ge2,\ L_d=\operatorname{lcm}(1,\dots,d)\)，有理节点 \(x_i=j_i/Q>0\)，整数指数 \(a_i\) 还满足 \(b_i=-a_i x_i\in\mathbb Z\)。取负求导符号，要求
\[
 \sum_i a_i x_i=-1,\qquad \sum_i a_i x_i^k=0\quad(2\le k\le d).
\]
可按需添加零节点消去常数。记 \(X_p,Z_p\) 为[局部对数及分圆权重差](gamma_polynomial_cm_zh.md)。则 \(L_d\mid Q\)。对 \(5\le p\le d\)，有
\[
 v_p(Q)=\lfloor\log_p d\rfloor\ \Longrightarrow\
 X_p\equiv Z_p\equiv0\bmod p .
\]

## 证明

整除性由[整数求导条件](gamma_grid_derivative_zh.md)得到。令 \(h=\lfloor\log_p d\rfloor\)。因为
\[
 \sum_i b_i f(j_i)=f(0)\qquad(\deg f<d),
\]
可取 \(f(j)=\binom{j-1}{p^h-1}\)。该多项式在整数点模 \(p\) 恰为 \(p^h\mid j\) 的指示函数，由 Lucas 同余可见。故 \(\sum_{p^h\mid j_i} b_i\equiv1\bmod p\)。当 \(v_p Q=h\) 时，余下项正是分母含 \(p\) 的节点，质量模 \(p\) 为零。这就是所需的局部同余。

## 最小放宽幅度

对每个 \(5\le p\le d\) 任意指定剩余类 \(\tau_p\)，令 \(S\) 为目标非零的素数集合。实现 \(X_p\equiv Z_p\equiv\tau_p\bmod p\) 的最小公分母为
\[
 Q_*=L_d\prod_{p\in S}p .
\]
必要性如上。对任意 \(L_d\mid Q\) 用
\[
 T_v(Q)=-Q\sum_{j=1}^d
 \frac{(-1)^{j-1}}j\binom dj F_v(1+j/Q).
\]
指数与指数乘节点均为整数，矩条件由前向差分给出。若 \(v_p Q>h\)，则所有 \(1\le j\le d\) 的节点分母均含 \(p\)，故局部值为 1 模 \(p\)。以 \(T_v(L_d)\) 为起点，对每个 \(p\in S\) 加上 \(\tau_p\) 的整数代表乘
\(T_v(pL_d)-T_v(L_d)\)，只改变指定素数的剩余类，完成构造。

当 \(d\) 趋向无穷，以上全部组合的实误差一致满足
\[
 |X_\infty-\gamma|\le\exp(-d^2+o(d^2)).
\]
事实上在每个尺度上，Taylor 展开到 \(d\) 次后，余项绝对值至多为 \(O(Q 2^d(d/Q)^{d+1})\)。整数代表取 \(0,\dots,p-1\)，总放大倍数至多多项式大小。由此可见，局部剩余类与共用分母的限制直接相关，单从这种实端精度无法恢复它。

