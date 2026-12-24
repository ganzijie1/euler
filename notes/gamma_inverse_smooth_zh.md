# 非零质量和对数抵消的小系数构造

令 \(d=4^h,\ L=d\)。对任意给定 \(c>0\)，存在常数 \(C_c\)，使充分大的 \(d\) 时有整数向量
\[
 w_{Ln}=n^d q_n,\quad d^2\le n\le C_c d^2,\qquad
 \sum |q_n|\le e^{O(d)},
 \quad \sum w_i=(6^d d!)^2,\qquad \sum w_i\log i=0.
\]
其余权重为零。头 \(d\) 个倒数矩全消失，而且
\[
 0<(6^d d!)^2\gamma-\sum w_i h_i\le\|K_w\|_*\le e^{-cd}.
\]
本构造没有要求调和值为整数。

## 在 2 与 3 的幂上分配质量

取 \(B=6^d d!\)。先求 \(V_j=j^d v_j\)，满足
\[
 \sum V_j=B,\quad \sum V_j\log j=-h B\log 2,
 \quad d\le j\le 9d,\quad \sum |v_j|\le e^{O(d)} .
\]
令 \(R\) 为最小的满足 \(3^R\ge d\) 的非负整数。对 \(0\le r\le R\) 取最小 \(u_r\ge0\)，使 \(m_r=2^{u_r}3^r\ge d\)。则 \(m_r<3d,\ u_R=0\)。

可用 \(\sum s_rm_r^d=d!\) 且 \(\sum|s_r|\le e^{O(d)}\)。依次对 \(r<R\) 将剩余量除以 \(3^{rd}\)，选 \(0\le s_r<3^d\) 消去所得整数模 \(3^d\) 的余数，因 \(2^{du_r}\) 为单位。最后用 \(m_R^d\) 除尽，最后系数绝对值至多 \(1+R9^d\)。

将 \(6^ds_r m_r^d\) 按比例 \(1+h+u_r+r,\ -h-u_r,\ -r\) 分配到 \(m_r,2m_r,3m_r\)，各项均整除以对应下标的 \(d\) 次幂，且达到指定的质量与对数和。

最后还可保证 \(\sum v_j/j^2\) 为正且占绝对值和的固定比例。取固定常数 \(M>12\) 足够大，使上面已有的 \(\sum |v_j|\le (M/2)^d\)，再在 \(V_d,V_{2d},V_{4d}\) 加上
\[
 (4d)^d M^d(1,-2,1).
\]
质量与对数和不变。这时 \(\sum v_j/j^2\sim(4M)^d/d^2\)。

## 两组下标相乘

取大固定整数 \(K>10,\ a=Kd\)，令
\[
 U_i=6^d i^d(-1)^{i-a}\binom d{i-a}\quad (a\le i\le a+d),
 \qquad w=\sum_{i,j} U_i(2V_j-U_j)e_{Lij}
\]
其中区间外各项视为零。由差分 \(\sum U_i=B\)，并且 \(\sum U_i i^{-r}=0\) 对 \(1\le r\le d\) 成立。故所需质量与矩条件满足。对数和为 \(B^2\log L+2B\sum V_j\log j=0\)，对 \(q_n\) 的要求由卷积直接得到。

## 方向与大小

记 \(H=\sum_{i=a}^{a+d}1/i,\ P=\prod_{i=a}^{a+d}1/i\)。[平移差分的导数估计](gamma_inverse_shift_zh.md)给出
\[
 \sum_i U_i\frac{y^2}{i^2+y^2}=BPH y^{d+2}(1+O(H^2y^2))
\]
因为 \(d\) 为 4 的倍数。令 \(y=t/(Lj)\)，则
\[
 K_w(t)=BPH (t/L)^{d+2}\big(Z+O(H^2Zt^2/d^4)\big),\qquad
 Z=\sum_j (2V_j-U_j)j^{-d-2}\sim2(4M)^d/d^2.
\]
这里 \(U\) 的绝对贡献至多 \(12^d/a^2\)，\(V\) 中的主项在 \(j=d\)。积分后得到
\[
 B^2\gamma-\sum w_i h_i
 =\frac{2BPH Z(d+1)!\zeta(d+2)}{(2\pi L)^{d+2}}(1+O(d^{-2})).
\]
绝对积分同样满足此式。由 \(P\le(Kd)^{-d-1}\) 与 \(L=d\)，上界为 \(d^{O(1)}(24M/(2\pi K))^d\)，选 \(K\) 充分大即得。


