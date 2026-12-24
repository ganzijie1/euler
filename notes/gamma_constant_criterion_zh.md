# 用整数多项式逼近常数 1 的等价判据

固定任意正整数序列 \(L_h\)。对每个 \(h\ge1\)，考虑有限整数序列 \(u_n\)，下标 \(n\ge L_h\)。记
\[
 Z(x)=\sum u_n x^{n-1},\qquad c_n=\binom{n+h-1}h u_n .
\]
要求
\[
 (1-x)^h\mid Z,\qquad \prod n^{c_n}=1,\qquad \sum c_n H_{n-1}\in\mathbb Z .
\]
定义如下纯有理数目标的下确界
\[
 \delta_h=\inf\left(1-2\sum_n\frac{u_n}{n}+\sum_{m,n}\frac{u_m u_n}{m+n-1}\right).
\]
括号中的值为 \(\int_0^1(1-Z)^2\)。有以下二分结论。

* 如果 \(\gamma\) 无理，则每个 \(h\) 都有 \(\delta_h=0\)。
* 如果 \(\gamma\) 有理，则 \(\delta_h=1-4/\log^2h+O(1/\log^3h)\)。

因此只需在无穷多个 \(h\) 上达到小于 \(1/2\) 的值。选择其他固定的 \(0<\eta<1\) 作为阈值同样成立。

## 证明

由[固定投影闭包](gamma_beta_closure_zh.md)和[任意整数投影的实现](gamma_signed_surjectivity_zh.md)，
\[
 \delta_h=\frac{\operatorname{dist}(\int_0^1 K_h,\ \gamma\mathbb Z+\mathbb Z)^2}{\|K_h\|_2^2},
 \qquad K_h(u)=\int_0^1\frac{t^{h-1}\,dt}{\pi^2+\log^2(u(1-t)/t)}.
\]
若 \(\gamma\) 无理，该加法群稠密。若 \(\gamma=a/b\) 既约，加法群为 \((1/b)\mathbb Z\)。由于 \(0<\int K_h\le1/(\pi^2h)\)，充分大时最近的点为零。故 \(\delta_h=1-R_h^2\)，引用前述 \(R_h\) 展开即可。

充分性也有直接证明。若目标值小于 \(1/2\)，则
\[
 \left|\left(\sum c_n\right)\gamma-\sum c_n H_{n-1}-\int K_h\right|
 <\|K_h\|_2/\sqrt2.
\]
因 \(\int K_h/\|K_h\|_2\to1\)，所得整数线性式充分大时严格为正且趋于零。

## 有限例子

在 \(h=16,L_h=18\) 时，[这组系数](gamma_constant_17.json)的最大下标为 102。用[标准库核验](check_gamma_constant.py)逐项检查三个条件得到平方积分距离约 \(0.29857552334\)。这只验证了一个阶数。
