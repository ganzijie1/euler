# 同一条素数幂序列上的全部伸缩

固定素数 p，令 \(E_d(s)=\Gamma(1+ds)\)。取有限集合 \(I\subset\mathbb Z^D\)，令
\[
 F(s)=\sum_{\alpha\in I} R_\alpha(s)
 \prod_{d=1}^D E_d(s)^{\alpha_d},
 \qquad R_\alpha\in\mathbb Q_p(s)\setminus\{0\}.
\]
这里只在正整数处用普通阶乘取值。定义 \(w(\alpha)=\sum d\alpha_d\)。若 I 非空，则存在整数 j、c 使
\[
 v_p(F(p^k))=\min_{\alpha\in I} w(\alpha)
 \frac{p^k-1}{p-1}+jk+c
\]
对所有充分大的 k 成立。

## 实数处的有限零点

记 \(H_\alpha(n)=\prod_{d=1}^D((dn)!)^{\alpha_d}\)，相邻项之比为 \(h_\alpha(n)=\prod_d\prod_{l=1}^d(dn+l)^{\alpha_d}\)。若 \(\alpha\ne\beta\)，则 \(h_\alpha/h_\beta\) 不可能等于 \(f(n+1)/f(n)\)，其中 f 为非零有理函数。事实上，设 d 为两指数不同的最大下标，在 \(-1/d+\mathbb Z\) 上取零极点阶数之和，左侧为 \(\alpha_d-\beta_d\ne0\)，右侧为零。

对实系数有理函数 \(R_\alpha\)，非空和 \(\sum R_\alpha(n)H_\alpha(n)\) 在充分大的整数上严格同号。对项数归纳即可。选一项 \(\beta\) 并将全式除以它，再取向前差分，常数 1 消失。剩下的每个非零系数项仍非零，否则 \(h_\alpha/h_\beta\) 是上述有理比。由归纳假设，差分最终严格同号，所以原比值最终严格单调，从而最终严格同号。

## 同权项的解析插值

对每个 \(d\ge2\)，置 \(C_d(n)=(dn)!/(n!)^d\)。按[单条序列证明](gamma_quantum_singleray_zh.md)，将 \(A(x)\) 换成 \(D(dx)-dD(x)\)（这里 D 为该文的级数），即得零点附近的解析芽 \(V_d(p^k)=C_d(p^k)\) 对充分大的 k 成立。所用比值确有
\[
 C_d(pn)/C_d(n)=
 \prod_{a=0}^{d-1}\prod_{1\le h\le pn,\ p\nmid h}(1+apn/h)
 \equiv1\bmod p^{k+1},\qquad n=p^k.
\]
因此每个 \(V_d(0)\ne0\)。

所有 \(V_d,\ d\ge2\) 在 \(\mathbb Q_p(x)\) 上代数独立。否则清分母后，代入 \(p^k\) 得到一个有理条目的无限矩阵，其有限列在 \(\mathbb Q_p\) 上相关，因而在 \(\mathbb Q\) 上相关。不同 \(C_d\) 单项式对应不同的阶乘指数列，违反实数处的有限零点结论。

最后，在同一权 w 中，每项皆为 \((n!)^w\prod_{d\ge2} C_d(n)^{\alpha_d}\)。同权但不同的指数在 \(d\ge2\) 处必有差异。故提取阶乘因子后，每组给出非零亚纯芽，沿 \(p^k\) 赋值最终为整数斜率的线性函数。最小权的一组最终唯一主导，得证。

## 实数一阶关系

若各系数在 0 正则且有理，则
\[
 F'(0)=\sum_\alpha R'_\alpha(0)
 -\gamma\sum_\alpha w(\alpha)R_\alpha(0).
\]
所以一阶导数里乘 \(-\gamma\) 的权，恰好也是素数幂取样时各组的阶乘增长率。单独每组都可检测，实端多个权之间的抵消能否传给有限处仍待证明。
