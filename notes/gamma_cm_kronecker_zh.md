# 阿贝尔 CM 域的相对欧拉–克罗内克常数

以下沿用[奇特征的指数导子](gamma_cm_dirichlet_zh.md)，所有独立性陈述都以 [Long 与 Le Blanc 定理 9.2 的全部条件](https://hexagonmath.org/pdf/2612.01535v1#page=25) 为前提。记 \(E=\operatorname{ecl}(\varnothing)\)。

对阿贝尔 CM 数域 \(K\)，记 \(K^+\) 为其最大实子域，\(d_K=[K^+:\mathbb Q]\)。定义
\[
 \gamma_K=\lim_{s\to1}\left(\frac{\zeta_K'}{\zeta_K}(s)+\frac1{s-1}\right),\qquad
 Z_K=(\gamma_K-\gamma_{K^+})/d_K.
\]
由[阿贝尔数域的 Dedekind zeta 分解](https://planetmath.org/factorizationofthededekindzetafunctionofanabeliannumberfield)，用原始特征计数，
\[
 Z_K=\frac1{d_K}\sum_{\chi\in X_K^-} U_\chi,\qquad
 Z_K-\gamma=\frac1{d_K}\sum_{\chi\in X_K^-} V_\chi .
\]
这里 \(X_K^-\) 是经 \(K\) 分解的奇特征。取共同分圆域上的自同构 \(u\)，奇特征正交性给出
\[
 \partial_u(Z_K-\gamma)=
 \mathbf 1_{u|_K=1}-\mathbf 1_{u|_K=c}-1,
\]
\(c\) 为复共轭。在 \(u=c\) 时所有行都给出 \(-2\)。

## 关系的精确分类

令 \(F\) 遍历循环 CM 子域，\(B_F\) 是核恰好固定 \(F\) 的所有原始特征的 \(U_\chi\) 的平均。循环群的忠实特征将唯一的二阶元送到 \(-1\)，所以这些特征都奇。每个奇特征恰好归入一组，故
\[
 d_K Z_K=\sum_{\substack{F\subset K\\F\ {\rm cyclic\ CM}}}
 \varphi([F:\mathbb Q])B_F
\]
（含 \(F=K\) 的情形）。各 \(B_F-\gamma\) 的支撑互不相交，因此连同所有大于 1 的奇数阶 zeta 值在 \(E\) 上指数代数独立。

对有限个 \(K\)，令矩阵 \(A_{KF}=\mathbf1_{F\subseteq K}\varphi([F:\mathbb Q])/d_K\)。则 \(Z_K-\gamma\) 这组数的指数代数维数正好是 \(\operatorname{rank} A\)，所有普通多项式关系由左核的一次关系生成。因为各行和为 1，左核的系数和为零，每条这样的关系对 \(Z_K\) 也成立。若 \(\gamma\in E\)，则 \(Z_K\) 自身也有完全相同的关系分类。故找到一条超出这个左核的代数关系足以排除有理性。

即使不假定 \(\gamma\in E\)，任意两个不同的域都有 \(Z_K-Z_L\notin E\)。因为奇特征生成全部特征群（每个偶特征可写为两个奇特征的商），奇特征集合唯一决定域。特别地至多有一个 \(Z_K\) 属于 \(E\)。若有两个不同的虚二次域 \(K,L\)，则 \(\gamma_K-\gamma_L=Z_K-Z_L\) 也在 \(E\) 之外。
