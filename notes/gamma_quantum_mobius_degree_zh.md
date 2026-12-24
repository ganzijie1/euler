# 有限组素数所需的最小数域次数

设 \(S\) 是有限组奇素数，\(b\in\mathbb Q\) 在各 \(p\in S\) 处为单位。给定 \(1\le d_p\le N_p,\ d_p<p\)。取数域 \(K\)，要求在每个 \(p\in S\) 的每个地方 \(w\mid p\)，存在系数在 \(K_w\) 的连续 \(\mathbb Z_p\) 表示，维数至多 \(d_p\)，有一个矩阵系数到第 \(N_p\) 阶为止逐项模 \(p\) 匹配[修正后的阶乘样本](gamma_quantum_mobius_twist_zh.md)的导数。误差赋值按 \(v_p(p)=1\) 归一。则
\[
 \prod_{p\in S}p\ \mid [K:\mathbb Q],
\]
且该次数可以达到。即使允许在每个 \(K_w\) 上额外合成任意有限的 \(\mathbb Q_p\) 阿贝尔扩张，下界仍成立。

## 下界

固定 \(w\mid p\)，将额外的阿贝尔扩张记为 \(L\)。沿用[特征值论证](gamma_quantum_mobius_abelian_zh.md)，取 \(\lambda=(p-1)b\)。若匹配成立，必有一个特征值 \(\beta\) 满足
\[
 v_p(\log\beta-\lambda)\ge 1/(p-1).
\]
记 \(B=\mathbb Q_p^{\rm ab}\)。局部引理证明中的取根步骤说明 \(BK_w(\beta)\) 含有 \(B\) 上次数为 \(p\) 的扩张。由于 \([BK_w(\beta):BK_w]\le d_p<p\)，遂有 \(p\mid[BK_w:B]\)。由 \(B/\mathbb Q_p\) 正规，此次数为 \([K_w:K_w\cap B]\)。特别地 \(p\mid[K_w:\mathbb Q_p]\)。对所有 \(w\mid p\) 求和即得 \(p\mid[K:\mathbb Q]\)。

## 同时达到

取
\[
 K=\mathbb Q\big((1+p)^{1/p}:p\in S\big).
\]
显然 \([K:\mathbb Q]\le\prod_{p\in S}p\)。在任一 \(w\mid p\)，记 \(a=(1+p)^{1/p}\)。因剩余特征为 \(p\)，有 \(a\equiv1\) 模极大理想。又 \(\log a=\log(1+p)/p\in\mathbb Z_p^\times\)。因此
\[
 t\longmapsto a^{\,t\lambda/\log a}
\]
给出连续的一维表示，幂通过二项式级数定义。其导数依次为 \(\lambda^j\)，满足全部要求。由下界知数域次数取到等号。

这只要求系数域统一，各地的表示允许单独选择。仅要求每个素数选一个地方时，上述局部整除仍成立，对所有地方求和的论证则不适用。此处也没有从欧拉常数有理推出存在满足要求的数域。

## 每个素数只选一个地方

若 \(S\ne\varnothing\)，此时最小次数恰为 \(D=\max S\)。下界由 \(D\mid[K_w:\mathbb Q_D]\) 给出。为取到上界，对每个 \(p\in S\) 置
\[
 H_p(X)=(X^p-(1+p))X^{D-p}.
\]
按系数用中国剩余定理取首一整数多项式 \(H\)，次数 \(D\)，满足 \(H\equiv H_p\bmod p^5\)。由于 \(H(X+1)\) 在 \(D\) 处满足 Eisenstein 判据，\(H\) 不可约。记 \(K=\mathbb Q[X]/(H)\)。

取 \(a^p=1+p\)，在次数为 \(p\) 的域 \(F=\mathbb Q_p(a)\) 中，\(v_p(H(a))\ge5,\ v_p(H'(a))=1\)。Hensel 引理给出 \(H\) 的根 \(c\in F\)，满足 \(v_p(c-a)\ge4\)。因 \(v_p(a-1)=1/p\)，也有 \(v_p(c-1)=1/p\)，故 \(\mathbb Q_p(c)=F\)。嵌入 \(X\mapsto c\) 提供所需的一个地方，仍可使用前述一维构造。
