# 一次矩不变时的有理因子对照

采用[两尺度的乘积](gamma_split_scale_zh.md) \(B_*(u)\)。记求导权重为 \(b_x\)，设
\[
 R(u,z)=\prod_x(1+uxz/T)^{b_x}(1+kuxz/T)^{Cb_x}.
\]
对 \(0\le z\le1\)，用 \(4m\) 阶求导公式展开对数，在整个伸缩范围上
\[
 \log R(u,z)=uz+O\left((1+C)D(uD/C)^{4m+1}\right).
\]
增大固定的 \(A\) 后，即便乘以任意预先指定的固定次幂 \(m^a\)，此余项相对于 \(E(u)=\log B_*(u)-u\gamma\) 仍一致趋于零。这里使用正平方积分下界 \(E(u)\ge C e^{-O(m)}(u/C)^{2m}\)，该下界由[原证明](gamma_polynomial_product_zh.md)以 \(T/(ku)\) 代替原尺度得到。

若 \(\gamma=a/b\)，用固定因子 \(R(u,1)^a\) 修正 \(B_*(u)^b\) 后，
\[
 \log(B_*(u)^b/R(u,1)^a)=bE(u)(1+o(1)).
\]
以下比较保留相同的 \(B_*(u)^b\)，因而一次矩、费马曲线、Hodge 指标和几何特征均相同。

设 \(N=m^2,\ M=\operatorname{lcm}(1,\ldots,N)\)，取 \(a_m=\lfloor M\gamma\rfloor\)。可以用不同素数的最大幂 \(P\le N\) 分解
\[
 a_m/M=c_0+\sum_P c_P/P,\qquad 0\le c_P<P,\quad |c_0|\le N .
\]
逐个模 \(P\) 求 \(c_P M/P\equiv a_m\bmod P\) 即可。于是正有理数
\[
 R_*(u)=R(u,1)^{c_0}\prod_P R(u,1/P)^{c_P}
\]
满足
\[
 \log R_*(u)=u\gamma+O(u/M)+o(E(u))=u\gamma+o(E(u)).
\]
因为 \(\log M\sim m^2\)，所有有理因子的权重总量和单个参数的分母仍在 \(m,T\) 的多项式范围内。故无条件有
\[
 \log(B_*(u)^b/R_*(u)^b)=bE(u)(1+o(1)).
\]
这个对照用了随 \(m\) 变化的有理数，不能代替固定的 \(a/b\)。它说明要把局部信息转成所需的复数下界，必须对有理修正本身加以区分。

[局部插值估计](gamma_log_interpolation_zh.md)中 \(r\le C^{1/3}\) 且 \(C=m^{O(1)}\)，故 \(s=\lfloor m^{1/3}\rfloor\) 时 \(\log\binom{r+s}{s}=O(s\log m)\)。二进制损失为 \(O(m^{2/3}\log m)=o(m\log m)\)。该局部估计在两种修正下相同。

## 还可固定有限多个素数处的同余

给定有限素数集 \(S\)、正整数 \(a,b\) 和固定 \(K>0\)，记 \(L=\lceil K m\log m\rceil\)。存在额外的正有理因子 \(J_m(u)\)，满足
\[
 v_p(J_m(u)-1)\ge L\quad(p\in S),\qquad
 \log J_m(u)=u(b\gamma-a)+o(E(u)).
\]
它仍可写成多项式个小分数的整数次幂的乘积，每个底数的分子、分母和权重均为 \(m^{O_{S,K,a,b}(1)}\)。

取 \(F\) 为 \(S\) 中各素数幂的乘积，使所有非零节点 \(x\) 在每个 \(p\in S\) 处满足 \(v_p(Fx)\ge L/m+2\)。因 \(x\) 的分母至多 \(D\)，\(F\) 可取多项式大小。取 \(M'\) 为 \(M\) 的去 \(S\) 部分，\(B=\prod_{p\in S}p^L\)。取整数 \(n\) 为 \((b\gamma-a)M'/(BF)\) 的最近整数。则
\[
 q=nB/M',\quad |Fq-(b\gamma-a)|\le FB/(2M')\le e^{-m^2/2}
\]
对充分大 \(m\) 成立。将 \(q\) 按前文拆成 \(c_0+\sum c_P/P\)，各 \(P\) 均与 \(B\) 互素。约定 \(c_1=c_0\) 并把 \(P=1\) 纳入下式。

取充分大的固定 \(H\)，令 \(V\in[m^H,2m^H]\) 为与 \(B\) 互素的整数，置
\[
 J_m(u)=\prod_{P,x}\left(1+\frac{uFx}{VP}\right)^{V c_P b_x}.
\]
实对数的一次项为 \(uFq\)，二至 \(4m\) 次项消失。取 \(H\) 充分大后，其余实误差为 \(o(E(u))\)。在 \(p\in S\) 处同样应用对数展开，一次项的赋值至少 \(L\)，余项的每项赋值至少 \(j(L/m+2)-v_p(j)>L\)，其中 \(j>4m\)。所有底数都在 \(1+p^2\mathbb Z_p\) 内，故得到要求的同余。

用 \(R(u,1)^aJ_m(u)\) 修正 \(B_*(u)^b\) 就能实现相同的实数逼近，同时修正因子与原因子的比值在这些固定素数处都接近 1。该构造不控制所有移动素数。
