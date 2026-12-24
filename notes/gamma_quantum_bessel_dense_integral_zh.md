# 固定整数线性形式的有理点分离

给定整数 \(b>0,a\)，对充分大的偶数 \(D\)，存在整数权重 \(w\)，下标至多 \(O(D^2)\)，总变差至多 \(\exp(O_{a,b}(D\log D))\)，使
\[
 \sum w_j=b,\quad \sum w_j\log j=0,\quad
 \sum w_j j^{-l}=0\ (1\le l\le D),\quad \sum w_j H_j=a.
\]
还可令 \(E(s)=\sum_jw_j h(js)\) 在任意不同正有理点间的差超越。于是 \(E(1)=b\gamma-a\) 恰是给定的形式。以下依赖此前的两项整数构造，均属研究草稿。

## 初始整数权重

取 \(m=D+1,\ 16m<p<32m\) 为素数，令 \(M=p^2-1\)。用[二次网格](gamma_inverse_quadratic_zh.md)的整数质量 1 解 \(Y\)。其总变差至多 \(\exp(O(D\log D))\)，由[原取整论证](gamma_inverse_one_zh.md)的多项式个核向量与系数界得到。另取[短插值构造](gamma_quantum_bessel_dense_short_zh.md)中最初的 \(W\)，置 \(B=(D!)^2\)，则 \(BW\) 为整数向量且 \(W\equiv\delta_1\bmod p\)。取 \(0\le t<p\) 使 \(tB\equiv b\bmod p\)，令
\[
 X=tBW+(b-tB)Y.
\]
所有下标不超过 \(M\)，前三组约束成立，且 \(X\equiv b\delta_1\bmod p\)。记 \(A(X)=\sum X_jH_j\)。第一倒数矩为零使它等于原调和值。因 \(M<p^2\)，有 \(A(X)\in\mathbb Z_p\)。

## 修正各素数处的分母

以下均使用向量
\[
 J(c,k)=\sum_{j=0}^m(-1)^j\binom mj(k-j)^D(\delta_{c(k-j)}-\delta_{k-j}),\qquad k>m.
\]
由差分，质量、对数和与指定倒数矩均为零。对每个素数 \(q\le p\)，令 \(Q_q\) 为不超过 \(M\) 的最大 \(q\) 幂，则 \(Q_q>M/q\)。

当 \(q\) 为奇数，取 \(J_q=J(2,(Q_q+1)/2)\)。最大下标为 \(Q_q+1\le M\)，其余下标小于 \(Q_q\)。因此
\[
 Q_q A(J_q)\equiv ((Q_q+1)/2)^D\not\equiv0\pmod q.
\]
对 \(q=2\)，取最小奇数 \(k\) 满足 \(3k>Q_2\)，令 \(J_2=J(3,k)\)。有 \(3k\le Q_2+5\le M\)。末个不等式由 \(p^2\equiv1\bmod 8\) 及 \(p^2-1\) 不是 2 的幂得到（相邻偶数 \(p-1,p+1\) 同为 2 的幂只可能 \(p=3\)）。除首项外至多 \(j=1\) 的项跨过 \(Q_2\)，它的系数为偶数。因此 \(Q_2 A(J_2)\equiv1\bmod2\)。

先加 \(p t_p J_p,\ 0\le t_p<p\)，令 \(A(X)\equiv a\bmod p\)。再对各 \(q<p\) 加
\[
 t_q p^2\prod_{s<p,\ s\ {\rm prime},\ s\ne q}Q_s\ J_q,\qquad 0\le t_q<Q_q.
\]
前面的单位同余保证可以令 \(Q_q A(X)\equiv0\bmod Q_q\)，即在该处整。其他小素数处的整性与 \(p\) 处的指定同余保持。

最后依次从大到小处理 \(p<\ell\le M\) 的素数。加
\[
 t_\ell p^2\prod_{s<p,\ s\ {\rm prime}}Q_s\ J(2,(\ell+1)/2),\qquad 0\le t_\ell<\ell.
\]
同样可使调和值在 \(\ell\) 处整，且最大下标 \(\ell+1\) 为合数，已经处理的较大素数不受影响。现在 \(A(X)\) 为整数，且 \(p\mid a-A(X)\)。所有乘数至多 \(\exp(O(D\log D))\)，每个差分向量的总变差至多 \(2^{m+1}M^D\)，故总高度满足要求。

## 最后两个调整

用[单位步长构造](gamma_quantum_bessel_dense_unit_zh.md)的整数向量 \(V\)，加 \((a-A(X))V\)。它保持模 \(p\) 条件并使调和值等于 \(a\)。

记 \(o\) 为奇下标权重和。取 \(U=J(2,m+1)\)，所有贡献给 \(o(U)\) 的项符号相同，故其非零。取单位步长构造中的纯 3 幂向量 \(V_3\)，它满足 \(o(V_3)=0,\ A(V_3)=3^h\)。令 \(C=\operatorname{lcm}(1,\dots,2m+2)\)，则整数向量
\[
 Z=pC(3^h U-A(U)V_3)
\]
保留所有约束与模 \(p\) 条件，且 \(o(Z)\ne0\)。加适当整数倍使 \(o(w)<0\)，所需倍数的绝对值至多 \(1+|o(X)|\)（这里 \(X\) 已作单位步长修正）。所有高度界保持。

[两点差值论证](gamma_quantum_bessel_dense_pair_zh.md)中，整数 \(s\) 与非整数半整数 \(t\) 的最后一种可能要求 \(v_2(s/t)=2o(w)/b\)。左侧至少为 1，右侧为负，故仍被排除。

这个构造把给定的整数形式嵌入一族有强分离性质的函数。尚缺在 \(s=1\) 对该形式的非零性估计。
