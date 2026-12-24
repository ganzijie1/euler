# 双重节点的有限和公式

在 [二秩修正](gamma_bessel_periodic_zh.md) 中取 \(t=1\)，记 \(D_n=D_n(1), B_n=B_n(1)\)。以下公式只需 \(O(n)\) 次有理数运算，未计整数位数增长。记
\[
 p_k=\left(\frac{(n+k)!}{k!(n-k)!}\right)^2,\qquad
 e_k=2p_k(2H_n-H_{n+k}-H_{n-k}+H_k),
\]
\[
 f_k=\sum_{i=0}^{k-1}\frac{1}{(i!)^2},\quad
 g_k=\sum_{i=0}^{k-1}\frac{H_i}{(i!)^2},\quad
 t_k=(e_k-4H_np_k)f_k+2p_k g_k .
\]
所有外层求和从 \(k=1\) 到 \(n\)。定义
\[
 a=1+\sum(p_k f_k-kt_k),\quad u=\sum t_k,\quad
 v=-\sum k p_k,\quad w=1+\sum p_k,
\]
\[
 r=\sum(p_k-k e_k),\qquad s=\sum e_k.
\]
则
\[
 D_n=aw-uv,\qquad B_n=u(r+1)-as.
\]

## 证明

设 \(J=(1+L)^{-1}\)。矩阵 \(I_2+(\alpha,\beta)^\top J(V,U)\) 的两行依次为 \((a,u),(v,w)\)。第二行与 \(e_1J(V,U)=(r,s)\) 由移位公式直接得到。

第一行用真分式的全部留数之和取无穷远的 \(x^{-1}\) 系数。第 \(j-1\) 次移位后，原先在 \(-k\) 的极点仅在 \(k\ge j\) 时保留，移到 \(-k+j-1\)。含入逆算子中的符号，所乘多项式为 \((x(x-1)\cdots(x-j+2))^2\)。在新极点处其对数导数等于 \(-2(H_{k-1}-H_{k-j})\)。因此对 \(U\)，新二阶系数为 \(p_k/((k-j)!)^2\)，一次系数为
\[
 \frac{e_k-4H_np_k+2p_kH_{k-j}}{((k-j)!)^2}.
\]
对 \(V\)，一次系数为上式乘 \(-k\) 再加新二阶系数。先对 \(1\le j\le k\) 求和即得第一行。

由行列式引理得到 \(D_n\)。再由 \(1+A=1+L+V\alpha+U\beta\) 得
\(D_n(1+A)^{-1}U=J(-uV+aU)\)。
使用 \(\rho A=e_1-\alpha\) 及 \(B_n=-D_n\rho A(1+A)^{-1}U\)，展开即得分子公式。

[精确检验](check_gamma_bessel_period.py) 用原矩阵独立核对 \(1\le n\le15\)，并核对 \(0\le j<n\le100\) 的全部同余。
