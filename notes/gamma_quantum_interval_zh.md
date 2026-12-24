# 两伸缩判据的区间长度

沿用[半阶整函数的记号](gamma_quantum_halfshifts_zh.md)。若 \(a+b\gamma=0\)，则对任意 \(T>8\)，可取
\[
 H(x)=\int_0^T J_0(2\sqrt{xt})w(t)\,dt,\qquad \int_0^T w(t)\,dt=0,
\]
其中 w 至少二次连续可微，支撑紧含于 \((0,T)\)。可同时指定每个
\(h_n=(n!)^2[x^n]H\)
属于任意一个预先给定的剩余类 \(\eta_n+(2^n-1)\mathbb Z\)。特别地，可以在前文最小分母条件中任选一个容许解，再固定其模 \(2^n-1\) 的剩余类。这个表示给出增长界
\[
 |H(z)|\le \|w\|_1 e^{2\sqrt{T|z|}}.
\]

## 初始权重

令 \(L=\log2,\ \nu_k=2\pi k/L\)，P 为[周期和](gamma_quantum_twoshifts_zh.md)。用经典贝塞尔 Mellin 公式
\[
 \int_0^\infty J_0(2\sqrt{xt})x^{s-1}dx
 =t^{-s}\Gamma(s)/\Gamma(1-s),
 \quad 0<\Re s<1/4.
\]
在这个带内绝对可积。若 w 为所述光滑权重，分部积分两次，利用
\((t\,\partial_t J_0(2\sqrt{xt}))'=-x J_0(2\sqrt{xt})\)，知 \(H=O(1/x)\)。若质量为零，便可将变换延至非零虚轴。为使 \(\Delta_3 H\) 的周期和等于 P，需要
\[
 \int_0^T t^{i\nu_k}w(t)\,dt
 =\frac{L P_k\Gamma(1+i\nu_k)}
 {(3^{i\nu_k}-1)\Gamma(-i\nu_k)},\qquad k\ne0.
\]
右边随 \(|k|\) 指数衰减，因 Gamma 商模长为 \(|\nu_k|\)。存在光滑周期函数 W 使其一个周期内的这些积分矩等于指定值，常数项取零。取支撑紧含于 \((-\infty,\log T)\) 的光滑函数 \(\chi\)，使 \(\sum_j\chi(u+jL)=1\)，例如将一个在整段长度大于 L 的区间为正的非负截断函数除以其周期和。则 \(w_0(t)=\chi(\log t) W(\log t)/t\) 满足要求。
## 利用矩的自由度

取任一支撑紧含于 \((0,T/2)\) 的二次连续可微函数 q。把 \(w_0\) 改为
\[
 w(t)=w_0(t)+q(t/2)/2-q(t)
\]
不改变上述 Mellin 取值和质量，却将 h 的第 n 项改动
\((-1)^n(2^n-1)\int t^n q(t)\,dt\)。因而要逐项指定剩余类，只须在模整数意义下逐项指定 q 的矩。

选 \([\ell,r]\subset(0,T/2)\)，长度 \(4c>4\)。取正的 \(\epsilon\) 使稍微扩张后仍在此开区间。令
\(t(\theta)=(\ell+r)/2+2c\cos\theta\)，将有符号测度 \(2\cos(n\theta)\,d\theta/\pi\) 从 \([0,\pi]\) 推到该区间，再与支撑在 \((-\epsilon,\epsilon)\) 内质量为 1 的固定光滑函数卷积，记密度为 \(Q_n\)。对 \(n\ge1\)，
\[
 \int t^j Q_n(t)\,dt=0\quad(j<n),\qquad
 \int t^n Q_n(t)\,dt=2c^n .
\]
这由 \(t(\theta)^n\) 的最高 Fourier 系数直接得到，卷积不改变首个非零矩。所有固定阶导数范数关于 n 一致有界。

逐次取 \(q=\sum_{n\ge1}\lambda_nQ_n\)，就近舍入使 \(|\lambda_n|\le 1/(4c^n)\)，则 q 光滑且达到每个指定的模整数条件。由[两伸缩构造](gamma_quantum_twoshifts_zh.md)得 G。这里使用的 Mellin 公式见 [DLMF 10.22.43](https://dlmf.nist.gov/10.22#E43)。
## 当 \(T\le8\) 时唯一

若两个权重满足同样的周期和条件、质量条件和全部指定剩余类，记差为 g。则 \(e^u g(e^u)\) 的 L 周期和恒为零。事实上所有非零 Fourier 系数由 Mellin 公式消失，常数项由质量条件消失。置
\[
 q(t)=\sum_{j\ge1}2^j g(2^j t)=-\sum_{j\le0}2^j g(2^j t).
\]
则 q 支撑紧含于 \((0,T/2)\)，且 \(g(t)=q(t/2)/2-q(t)\)。所有正次矩 \(\int t^n q(t)\,dt\) 都是整数，零次矩记为 M。

在 \([0,4]\) 上取整数多项式
\[
 P_n(t)=2T_n((t-2)/2),\qquad P_0=2,\ P_1=t-2,\quad
 P_{n+1}=(t-2)P_n-P_{n-1}.
\]
则 \(\int P_n q\in2(-1)^n M+\mathbb Z\)。作 \(t=2+2\cos\theta\) 代换，由 Riemann–Lebesgue 引理这些积分趋于零，故 \(2M\in\mathbb Z\)，且积分最终恒为零。这迫使 \(q(2+2\cos\theta)\sin\theta\) 为有限余弦多项式，而它在端点附近为零，所以 q 恒为零。

因此 8 是可以任意指定所有剩余类的严格分界。在 \(T\le8\) 时，甚至只改变一个剩余类也不一定可能。具体地，若只改变第一个剩余类，则差 q 的一阶矩可能不整，其他正次矩均整。此时 \(\int t^2P_n(t)q(t)\,dt\) 全部为整数且趋于零，仍得 q 恒为零，故不能只改变第一项。

