# 局部系数比的行列式

沿用[同余分解](gamma_cm_factloopratio_zh.md)。对素数 \(p\)、\(c\in\mathbb Z_p\)、互异非负整数 \(n_i\) 及 \(0\le r_j<p\)，令
\[
 \Delta=\det\left(\frac{A_{pn_i+r_j}}{A_{pn_i}}\right)_{1\le i,j\le d}.
\]
则
\[
 v_p(\Delta)\ge d(d-1)+\sum_{i<j}v_p(n_i-n_j).
\]
并且除以 \(p^{d(d-1)}\prod_{i<j}(n_j-n_i)\) 后，剩余模 \(p\) 为
\[
 \det(h_{pk+r_j})_{0\le k<d,\ 1\le j\le d}.
\]

## 移位比的解析插值

写 \(u=1-p,\ t_n=[Y^n]T(Y)\)，\((X)_k=X(X-1)\cdots(X-k+1)\)。取系数在 \(\mathbb Z_p\) 且趋零的幂级数环，以最大系数绝对值为范数。存在 \(g\equiv1\bmod p\) 满足
\[
 g(X)=1+\sum_{k\ge2}\frac{p^{2k-2}(1-p^{1+v_p(k)})}{k u^k}
 \frac{(X-1)_{k-1}}{\prod_{i=1}^{k-1}g(X-i)}.
\]
确实，各标量因子的赋值为 \(2k-2-v_p(k)\ge1\) 且趋于无穷。平移保持单位球，取逆在 \(1+p\) 倍单位球的平移集上等距。故右端为收缩映射。由 \(T\) 的对数导数递推及整数点的逐项截断，
\[
 g(n)=p^2 n t_n/(u t_{n-1}),\qquad n\ge1.
\]
这里可同时用归纳证明各 \(t_n\ne0\)，因为由前项计算的比等于一个单位。

令 \(B_k(X)=(X)_k/\prod_{i=0}^{k-1}g(X-i)\)，则 \(B_k\equiv(X)_k\bmod p\)。故
\[
 C_r(X)=\sum_{k\ge0}p^{2k}u^{-k}h_{pk+r} B_k(X)
\]
在同一环中，且 \(C_r(n)=A_{pn+r}/t_n\)，\(C_0\equiv1\bmod p\)。所求系数比即由 \(C_r/C_0\) 插值。

## 外幂

先截断上式，再用 Cauchy–Binet 公式。下标组 \(0\le k_1<\cdots<k_d\) 给出因子 \(p^{2\sum k_i}\)。每个 \(\det B_{k_j}(n_i)\) 又都可除以 Vandermonde 积，因为多项式截断的交替式在整数系数环内可除，取极限后仍可除。最低指数 \(d(d-1)\) 仅在连续下标 \(0,\ldots,d-1\) 达到。此时除去 Vandermonde 后模 \(p\) 等于 1，由各降阶乘首一得到。更具体地，将每列写成降阶乘加 \(p\) 倍整级数，展开后各项仍可先除 Vandermonde。因 \(u,C_0\) 模 \(p\) 均为 1，得出所述余数。

[有理计算](verify_gamma_cm_factloopdet.py)在 \(p=2,3,5,7,11\)，参数 \(0,1,-1,3/13\)，每个大小 \(1\le d\le p\) 上检验首尾列的行列式。归一化后的 \(p\) 阶余数有时为零，例如 \(p=7,c=0\) 时首块秩只有 6。
