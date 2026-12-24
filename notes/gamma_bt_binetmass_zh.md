# 有理伸缩、对数赋值与偶次矩的精确代价

令 \(\lambda>0\)，定义
\[
 J(\lambda)=\int_0^\infty e^{-2x}(\coth x-\lambda\coth(\lambda x))\,dx
 =\psi(1/\lambda)+\gamma+\log\lambda+(\lambda-1)/2.
\]
最后一式由 Binet 公式
\(\int_0^\infty e^{-2ax}(\coth x-1/x)\,dx=\log a-\psi(a)-1/(2a)\)
相减得到。也可直接对 \(a\) 求导，展开 \(\coth x=1+2\sum_{k\ge1}e^{-2kx}\)，再用两边在无穷远趋零定常数。因此
\[
 J(0^+)=\gamma-1/2,\qquad J(1/m)=H_m-1/(2m)-\log m-1/2.
\]
这给出[倍角公式](gamma_bt_binetdup_zh.md)的实端解释。对 \(t=\cosh x-1\)，有
\(\sinh(\lambda x)/(\lambda\sinh x)\to H(t)\)，负的对数导数正是上式被积函数中的括号。消去伸缩参数的前 \(D\) 个偶次矩，便消去了 \(\lambda\coth(\lambda x)-1/x\) 的前 \(D\) 项。

## 单个素数处的最优值

取素数 \(p\)，\(D\ge1\)。允许正有理参数 \(\lambda_i\in\mathbb Z_p\)，有理权重 \(w_i\) 满足
\[
 \sum_i w_i=1,\qquad \sum_i w_i\lambda_i^{2j}=0\quad(1\le j\le D).
\]
要求 \(\sum_i w_iJ(\lambda_i)\) 的代数数对数部分在 \(v_p^{\log}\) 下为零。由[有理参数的 Gauss 公式](gamma_dwork_rational_zh.md)，当 \(\lambda\) 为 \(p\) 进单位时该部分的像为零，当 \(p\mid\lambda\) 时为 \(-1/(p-1)\)。因此附加条件为
\[
 \sum_{p\mid\lambda_i}w_i=0 .
\]
权重公分母的最小 \(p\) 指数恰为
\[
 s=\left\lfloor\frac{2D}{p-1}\right\rfloor.
\]

## 下界

令 \(f(x)=\mathbf1_{p\mid x}\)。其 Mahler 系数 \(a_k=\Delta^k f(0)\) 对 \(k\ge1\) 满足
\[
 a_k=p^{-1}\sum_{\zeta^p=1}(\zeta-1)^k,\qquad
 v_p(a_k)\ge\lceil k/(p-1)\rceil-1 .
\]
由单位根筛和 \(v_p(\zeta-1)=1/(p-1)\)（\(\zeta\ne1\)）得到。二项式展开先在非负整数成立，由一致收敛延拓到 \(\mathbb Z_p\)。奇素数时截断至 \(2D\) 次并取偶部，得到次数至多 \(2D\) 的偶多项式 \(P\)，在 \(\mathbb Z_p\) 上满足 \(P\equiv f\bmod p^s\)。当 \(p=2\) 时先截断至 \(2D+1\) 次，取偶部损失一层，仍得到同一结论。两种情形都有 \(P(0)=1\)。

于是 \(1=\sum_i w_i(P(\lambda_i)-f(\lambda_i))\)，给出下界。

## 达到下界

先允许节点 0。若 \(p\) 奇，取 \(k=(s+1)(p-1)>2D\)。此时 \(v_p(a_k)=s\)，因为每个非平凡根均满足 \((\zeta-1)^{p-1}/p\equiv-1\) 模极大理想，由分圆方程直接得到。于是
\[
 F\longmapsto F(0)-\Delta^k F(0)/a_k
\]
在低次多项式上给出零点取值，并消掉 \(f\)。若 \(p=2\)，取 \(k=2D+2\)，用中心差分 \(\Delta^k F(-k/2)\) 及同一差分作用于 \(f\) 的值代替分子分母。分母赋值为 \(k-1\)，将正负相同绝对值的节点合并后所有分子系数均偶，包括中央二项式系数。故所需指数至多 \(k-2=2D\)。

最后用正节点 \(p,2p,\ldots,(2D+1)p\) 代替 0，取插值权重 \((-1)^{j-1}\binom{2D+1}{j}\)。它们对次数至多 \(2D\) 保持零点取值，也保持 \(f\) 的值，且权重为整数。全部节点再同乘任意正有理 \(p\) 进单位，条件不变，因此实端可同时缩至任意小。

## 同时施加多个素数条件

对有限素数集 \(S\)，若所有节点在每个 \(p\in S\) 处整且相应赋值均消去，公分母至少被
\(\prod_{p\in S}p^{\lfloor2D/(p-1)\rfloor}\)
整除。取所有 \(p\le2D+1\) 时该数是 \((2D)!\) 的倍数。本文的单素数构造只保证该素数处的赋值为零，未保证代数数的对数线性组合本身消失。权重的分母也不必等于最终逼近值的分母。
