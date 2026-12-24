# 零频率与整数矩的积分值

设实整函数 H 满足
\[
 H(0)=0,\quad H(x)=O(1/x)\ (x\to+\infty),\quad
 (n!)^2[x^n]H\in\mathbb Z .
\]
令 \(\mathcal V(T)\) 是半阶增长常数 \(\tau\le2\sqrt T\) 时全部 \(\int_0^\infty H(x)\,dx/x\) 的集合。则
\[
 \mathcal V(T)=
 \begin{cases}
 \{0\},&0<T<4,\\
 \mathbb Q,&T=4,\\
 \mathbb R,&T>4.
 \end{cases}
\]

## 临界值

由[平方可积表示](gamma_quantum_type_zh.md)与[贝塞尔 Mellin 公式](gamma_quantum_interval_zh.md)，存在支撑于 \([0,T]\) 的平方可积 w，满足
\[
 H(x)=\int J_0(2\sqrt{xt})w(t)\,dt,\quad
 \int w=0,\quad \int_0^\infty H(x)\frac{dx}x=-\int w(t)\log t\,dt.
\]
最后一式由 Mellin 变量趋零得到。若 \(T\le4\)，由[临界分类](gamma_quantum_classify_zh.md)得到 w 是标准半圆密度乘有理多项式。若 \(T<4\)，则 w 必为零。

在 \([0,4]\) 上令
\[
 w_n(t)=\frac{\sqrt{t(4-t)}}{2\pi}U_n((t-2)/2),
\]
其中 \(U_n\) 为第二类 Chebyshev 多项式。由 \(t=2+2\cos\theta\)，对应的测度按正向积分为
\[
 (\cos(n\theta)-\cos((n+2)\theta))\,d\theta/\pi.
\]
它对次数低于 n 的幂积分为零，n 次矩为 1，其他各矩为整数，由 \((2+2\cos\theta)^j\) 的 Laurent 展开即得。故整数矩和零质量恰好要求 w 为有限整数线性组合 \(\sum_{n\ge1}a_n w_n\)。由 \(\log(2+2\cos\theta)\) 的余弦展开，
\[
 L_n=-\int w_n(t)\log t\,dt=(-1)^n\left(\frac1n-\frac1{n+2}\right).
\]
该展开可先对 \(2\Re\log(1+r e^{i\theta})\) 积分，再令 \(r\uparrow1\)。特别地 \(L_{2m}=1/(2m(m+1))\)，其整数倍包含 \(1/m\)。

对应的贝塞尔变换等于
\[
 (-1)^n\big(J_n(2\sqrt x)^2-J_{n+2}(2\sqrt x)^2\big).
\]
逐幂验证时，\(J_n(2\sqrt x)^2\) 的第 j 项乘 \((j!)^2\) 后为 \((-1)^{j-n}\binom{2j}{j-n}\)，由二项卷积得到。由递推 \(J_n(z)+J_{n+2}(z)=2(n+1)J_{n+1}(z)/z\) 和固定阶 \(J_n(z)=O(z^{-1/2})\)，平方差为 \(O(1/x)\)。这证明临界值处恰好得到所有有理数。

## 超过临界值

取 \(c=T/4>1\)，用 \(w_{n,c}(t)=w_n(t/c)/c\)。其首个非零矩为 \(c^n\)，对数积分仍为 \(L_n\)。先取 \(w_*=\beta w_{1,c}/L_1\) 指定任意实积分 \(\beta\)。用
\[
 B_n=w_{n,c}-(L_n/L_{n+1})w_{n+1,c}
\]
逐次调整第 n 个矩至整数。每个调整系数模长至多 \(1/(2c^n)\)，积分保持不变。此级数连同去掉半圆因子后的所有固定阶导数一致收敛，因 \(U_n\) 的区间范数为 \(n+1\)，导数至多多项式增长。

为核对正轴衰减，对整数 \(k\ge0,\ z\ge1\) 有
\[
 |J_k(z)|\ll (1+k)z^{-1/2}.
\]
事实上用 Fourier 积分 \(J_k(z)=\pi^{-1}\int_0^\pi\cos(k\theta-z\sin\theta)d\theta\)，去掉宽度 \(2z^{-1/2}\) 的中心段，其余在 \(e^{-iz\sin\theta}\) 上分部积分一次即得。故上面每个平方差的 \(O(1/x)\) 常数至多随 n 多项式增长，可对指数衰减的系数求和。由此得到所有实数。

## 对原积分的意义

[两伸缩判据](gamma_quantum_twoshifts_zh.md)中即使不假设 \(a+b\gamma=0\)，也能照常匹配所有非零频率。此时令 \(R_0=F_{a,b}-\Delta_3 H\)，则
\[
 G(x)=\sum_{j\ge1}R_0(2^{-j}x)
 =\frac{a+b\gamma}{\log 2}-\sum_{j\ge0}R_0(2^jx).
\]
所以 G 在无穷远的极限正是零频率。H 的整除条件和临界增长代价本身没有迫使这一极限消失。

本篇把问题换为单个整函数的积分。若能构造积分为 \(\gamma\) 且满足上述整数矩的 H，则任意 \(T>4\) 都可行。在 \(T=4\) 处存在这样的 H 与 \(\gamma\) 有理等价。仍需利用 \(\gamma\) 的特殊性质来排除所有有限整数线性组合。
