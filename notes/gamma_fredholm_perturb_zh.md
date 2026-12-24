# 保留实误差和整数指数时的局部自由度

固定 \(p\ge5,\ q=p^h,\ m=(q-1)/2,\ D_m=\operatorname{lcm}(1,\ldots,2m)\)。沿用[中心差分的系数](gamma_fredholm_center_zh.md)。在实端取 \(F_\infty=\log\Gamma\)，在局部端取[相同的 \(G_p\)](gamma_fredholm_local_zh.md) 为 \(F_p\)。写
\[
 T_v(a,L)=\frac{L}{a}\sum_{j=1}^m c_j
 \big(F_v(1-aj/L)-F_v(1+aj/L)\big).
\]
原序列为 \(T_v(1,q)\)。令
\[
 U_v=\frac{p+1}{p}\big(T_v(p+1,p^2q)-T_v(1,p^2q)\big).
\]
则对任意指定的 \(\xi\in\mathbb Z_p\)，存在整数 \(0\le n_h<p^{3h}\)，使得
\[
 X_v=T_v(1,q)+n_h U_v,\qquad X_p\equiv\xi\pmod{p^{3h}}.
\]
同时 \(D_m X_v\) 的全部系数为整数，节点分母都整除 \(p^{h+2}\)，且
\[
 \frac{X_\infty-\gamma}{T_\infty(1,q)-\gamma}=1+O_p(q^3((p+1)/p^2)^{2m}).
\]

证明如下。两项的系数乘 \(D_m(p+1)/p\) 后分别含 \(pqD_mc_j\) 与 \((p+1)pqD_mc_j\)，故整性成立。实端积分误差中的每个节点从 \(j/q\) 改成 \(\rho j/q\) 时，\(0<\rho<1\)，被积函数至少缩小到原来的 \(\rho^{2m}\) 倍。这给出上式。局部端用 Bernoulli 展开，得
\[
 T_p(a,p^2q)=1-\log_p a+
 2\sum_{j=1}^m A_q(j)(\log_p j+R(p^2q/(aj))) .
\]
对 \(a=1,p+1\)，余项至少有六阶。于是
\(U_p\equiv-(p+1)\log_p(1+p)/p\equiv-1\bmod p\)。
在模 \(p^{3h}\) 意义下解一个单位系数的一次方程便可选择 \(n_h\)。

甚至取 \(n_h\) 为固定整数，也可以任意改变模 \(p\) 的值。若希望保留所有层间差在模 \(p^{3h}\) 下的首项，可将第 \(h\) 层目标改为 \(T_p(1,q)+\xi\)，同时令 \(n_h<p^{3h+3}\)，按模 \(p^{3h+3}\) 求解。于是相邻两层的差与原差模 \(p^{3h}\) 一致。实端误差估计仅多一个固定因子。

这排除了只凭上述整数性、实误差和层间精度唯一指定局部极限的做法。新节点的分母上界增加了固定因子 \(p^2\)，并未保留原来的最小节点集合。
