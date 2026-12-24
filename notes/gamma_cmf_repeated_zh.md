# 最小上移量重复时的分母

取[多参数比值](gamma_cmf_ratio_zh.md)的记号，假定 \(A_1=A_2\le\cdots\)，\(k\ge2\)。令 \(N_i=B_i+A_1,\ \Delta_l=A_l-A_1\)。对固定非零有理投影，既约分母 \(b_n\) 满足
\[
 \liminf_{n\to\infty}\log b_n/(n\log n)\ge1/(2r).
\]
本篇与[唯一最小值](gamma_cmf_tail_zh.md)互补。

## 多项式

取 \(j=A_1-m,\ N_*=\min N_i\)，令
\[
 w_j=j!\frac{\prod_i\binom{N_i}j}{\prod_{l\ge2}\binom{\Delta_l+j}j},\qquad
 c_j=\sum_iH_{N_i-j}-\sum_l H_{\Delta_l+j},\quad
 (Q,P)=\sum_{j=0}^{N_*}w_j(1,c_j)z^j .
\]
两端以外均有二重零点，故 \(V(X)=P_v(A_1-X)\) 给出比值
\([V(\theta)P+V'(\theta)Q](1)/[V(\theta)Q](1)\)。相应方程为
\[
 D=U(\theta)-zJ(\theta),\quad U(T)=\prod_l(T+\Delta_l),\quad
 J(T)=\prod_i(N_i-T),\qquad DQ=0,\quad DP=-D'Q.
\]
这里 \(D'\) 表示对 \(\theta\) 的形式导数。由 \(U\) 在零点与 \(J\) 在 \(N_*\) 的多重零点知道端点方程也成立。

## 低次数独立性

令 \(Y=(1,(\theta^lQ)_{l<r},(\theta^lP)_{l<r})^t\)，固定 \(m=\lfloor\lambda n\rfloor,\ 0<\lambda<1/(2r)\)。沿用[非对称三次幂](gamma_cmf_112_height_zh.md)的方法，移位因子为
\[
 R_i(t)=\prod_{h=0}^{i-1}U(t-h)\prod_{h=i+1}^m J(t-h).
\]
对 \(m<j\le N_*+m\)，可以选共同非零权重 \(\widetilde w_j\)，使 \(w_{j-i}=\widetilde w_j R_i(j)\)，并取
\(\widetilde c_j=\sum_l H_{N_l+m-j}-\sum_l H_{\Delta_l+j}\)。
在非零范围有 \(c_{j-i}=\widetilde c_j+R_i'(j)/R_i(j)\)，越界时 \(R_i,R_i'\) 同时为零。这些等式逐项取阶乘比即可验证。

任何行关系因此给 \(\mathcal A(j)+\widetilde c_j\mathcal B(j)=0\)，其中
\(\mathcal A=\sum(u_i R_i+v_i R_i'),\ \mathcal B=\sum v_iR_i\)，次数至多 \(rm+r-1\)。若 \(\mathcal B\ne0\)，交叉相乘再清分母，所得次数至多 \(2rm+O_r(1)<N_*-1\)。故 \(-\mathcal A/\mathcal B\) 的一阶差分是
\[
 -\sum_l1/(N_l+m-t)-\sum_l1/(\Delta_l+t+1).
\]
无穷远的 \(1/t\) 系数为 1，矛盾。于是两多项式均为零。对最高活动下标 \(i\)，较小下标项均被 \(J(t-i)\) 整除，本项中的 \(R_i\) 与之互素，因 \(m<n\) 且各不同 \(N_l\) 间距至少 \(n\)。所以次数小于 \(r\) 的 \(v_i\) 为零。依次消去全部 \(v_i,u_i\)，再消去常数行。

## 消失阶与高度

齐次基本矩阵取第一列 \(Y\) 及每个 \(Df=0\) 的两列，分别是函数块 \((f,-f\log z)\) 和 \((0,f)\) 的欧拉导数列，常数行均为零。对规则列剥离的 \(z\) 幂均为非正指数 \(-\Delta_l\)，第一列权为 0。对不规则列剥离整个指数因子及其幂次。由[尾项证明](gamma_cmf_tail_zh.md)中对数多项式递推可得剥离后矩阵及其逆在 \(\mathbb C(\log z)[[z]]\) 中。

对非零初始行 \(p\)，由低次独立性 \(pY\ne0\)，所以按权取最大权非零子式时可先选第一列。两个不规则列在所有非零子式中出现的总个数相同，因为子式只差常数。故相同的最大权论证得
\(\operatorname{ord}_0 pY\le sm+s(s-1)/2\)，其中 \(s\) 为行轨道秩。

系数除以该项阶乘后的公分母整除 \(\operatorname{lcm}(1,\ldots,Cn)^{O_r(1)}\)，绝对值上界 \(e^{O(n)}\)。于是[七维证明](gamma_ein_hp_all_a_zh.md)的整除与高度论证适用于 \(2r+1\) 维，给出最小非零整数关系高度的对数下界 \((1/(2r)-o(1))n\log n\)。对比值清分母所得关系行高度为 \(b_n n^{O(1)}\)，结论成立。
