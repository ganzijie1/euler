# 调和和首次越过整数的四舍五入例外

记 \(A_k=\min\{m:H_m>k\}\)。[OEIS A002387](https://oeis.org/A002387) 记录了对 \(k>1\) 的取整猜测 \(A_k=\lfloor e^{k-\gamma}+1/2\rfloor\)。以下推导表明，对每个 \(0<\theta<1/9\)，充分大的区间 \([K,K+K^\theta]\) 至多有两个例外。因此不超过 \(X\) 的例外个数是 \(O_\epsilon(X^{8/9+\epsilon})\)。

## 归约

由 \(H_m=\log(m+1/2)+\gamma+O(m^{-2})\)，若取整出错，则存在奇整数 \(b\) 满足
\[
 |2e^{k-\gamma}-b|\ll e^{-k}.
\]
因为令 \(m=\lfloor e^{k-\gamma}+1/2\rfloor\)，若 \(H_m\le k\) 或 \(H_{m-1}>k\)，相应半整数端点与 \(e^{k-\gamma}\) 的对数相差 \(O(m^{-2})\)。以下对任意固定 \(c>0\) 和 \(|ce^k-b|\le C e^{-k}\) 的普通整数逼近均成立。

## Hermite 整数矩阵

设有三个例外 \(k_0<k_1<k_2\)。令 \(t_i=k_i-k_0,\ T=t_2\le K^\theta\)。向量 \(b=(b_i)\) 与 \(c e^{k_0} v,\ v=(e^{t_i})\) 的差为 \(O(e^{-K})\)。取
\[
 n=\left\lfloor\lambda K/\log K\right\rfloor,\qquad
 \frac1{2(1-3\theta)}<\lambda<\frac1{1+3\theta}.
\]
对 \(j=0,1,2\)，置
\[
 f_j(t)=\frac{\prod_{i=0}^2(t-t_i)^n}{(t-t_j)(n-1)!},
 \quad F_j=\sum_{r=0}^{3n-1}f_j^{(r)},\quad Q_j=(F_j(t_i))_i .
\]
三个向量均为整数向量，因为节点处低于 \(n-1\) 阶的导数消失。它们线性无关。若一组线性组合 \(F\) 在三个节点均为零，由 \(F'=F-f\) 知 \(F\) 在每个节点至少有 \(n\) 阶零点，与次数上界矛盾，除非 \(F=f=0\)。再除去公共因子可知各系数全为零。

由分部积分
\[
 F_j(t_i)=e^{t_i}F_j(0)-\int_0^{t_i} e^{t_i-t}f_j(t)dt.
\]
余差的最大值 \(E\) 至多 \(T^{3n}e^T/(n-1)!\)，故 \(\log E\le[-\lambda(1-3\theta)+o(1)]K\)。又由积分 \(F_j(0)=\int_0^\infty e^{-t}f_j(t)\,dt\) 得
\[
 |F_j(0)|\le e^T(3n-1)!/(n-1)!\le\exp((2\lambda+o(1))K).
\]

## 非零整数行列式

取使 \(\det(b,Q_j,Q_l)\ne0\) 的两列。将各列分成 \(v\) 的倍数和余差，含两个主项的部分为零。由于 \(\|v\|\le e^{o(K)}\)，行列式绝对值至多
\[
 e^{o(K)}\big(e^K E^2+e^{-K+2\lambda K}E+e^{-K}E^2\big)=o(1).
\]
这是非零整数，矛盾。用二倍区间分块即得计数上界。这里的结论对 \(c\) 任意，未利用欧拉常数特有的算术性质。

## 独立数值检查

[整数矩阵与取整核验](../check_gamma_inverse_gap.py)检查全部 \(0<t_1<t_2\le11\)，\(1\le n\le8\) 的 440 组三阶矩阵，逐项检验阶乘整除、非零行列式和积分误差界。另以实球算术检验 \(2\le k\le1000\)，全部符合取整公式。用到[半整数处的调和数界](https://math.colgate.edu/~integers/v31/v31.pdf#page=8)
\[
 0<H_j-\gamma-\log(j+1/2)<1/(24(j+1/2)^2).
\]
