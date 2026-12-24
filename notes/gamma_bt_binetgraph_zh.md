# 阿代尔极限中的加法方向

允许整数权重的质量 \(b(w)=\sum w_i\) 变化。取[距离公式](gamma_bt_binetdistance_zh.md)的支撑和倒数矩条件、零对数和，以及 \(\sum|w_i|\le e^{2CN}\)。定义
\[
 \mathcal L=\{\lim (b(w),A(w))\in\widehat{\mathbb Z}\times\mathbb A_f:
             N\to\infty,\ \|K_w\|_*\to0\}.
\]
则
\[
 \mathcal L=
 \begin{cases}
 \{(u,\gamma u):u\in\widehat{\mathbb Z}\},&\gamma\in\mathbb Q,\\
 \widehat{\mathbb Z}\times\mathbb A_f,&\gamma\notin\mathbb Q.
 \end{cases}
\]

## 从数对到权重

对固定的正整数 \(b\) 与有理数 \(a\) 且 \(|a/b|\le2\)，可对一切充分大 \(N\) 实现 \((b,A)=(b,a)\)，并使绝对积分趋于 \(|b\gamma-a|\)。对 \(y=a/b\) 用距离公式，将全部权重乘 \(b\) 即可。若沿一列这样的数对 \(|b\gamma-a|\to0\)，逐项取 \(N\) 足够大，同时保证权重界。

## 两种情形

若 \(\gamma\) 有理，则 \(b(w)\gamma-A(w)\) 在有限阿代尔中收敛，故分母有界。实端绝对值趋零，只能最终为零。反过来，给定 \(u\)，取正整数 \(b_j\to u\) 及 \(a_j=b_j\gamma\)，用前述构造即得。

若 \(\gamma\) 无理，给定 \((u,v)\) 与正整数 \(M\)。取整数 \(b_0\) 及有理数 \(a_0\)，使 \(u-b_0,v-a_0\in M\widehat{\mathbb Z}\)。这可用中国剩余定理做到。由无理旋转的稠密性，存在任意大的正整数 \(k\) 与整数 \(l\)，使
\[
 |(b_0+Mk)\gamma-(a_0+Ml)|<1/M .
\]
取 \(M=j!\) 即得所求数列。

## 单点判据

因此只需证明 \((0,1)\in\mathcal L\) 即可推出无理性。其具体含义是总质量趋于零于每个有限处，调和值在完整有限阿代尔中趋于 1，且实核绝对积分趋于零。此处 \(1\) 是对角嵌入的整数。在该点附近，充分后面的调和值必须为整数。

逐素数极限可以由[局部修正](gamma_bt_binetadele_zh.md)任意实现。要在完整有限阿代尔中获得这条加法方向，仍须消除逃向越来越大素数的分母。上面的分类没有独立证明哪一种情形发生。
