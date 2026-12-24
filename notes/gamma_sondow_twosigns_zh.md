# 无理性与整数有理项下的最优阶正积分

设 \(\mathcal P_N\) 是所有双次数至多 \(N\)、开单位正方形内严格为正、对数全消、质量非零且有理项为整数的整系数分子。令
\[
 T_N=N\log\log N/\log N.
\]
以下两条等价。

* \(\gamma\) 无理。
* 存在 \(c>0\)，对无穷多个 \(N\)，有 \(F\in\mathcal P_N\) 满足 \(0<I(F)\le e^{-cT_N}\)。

后一条中的指数已达到[绝对积分下界](gamma_sondow_absolute_zh.md)允许的数量级。若 \(\gamma\) 有理，所有这些正积分都至少为其最简分母的倒数。下面证明另一方向，并给出每个次数上的两个可能结果。

## 对称的正分子

沿用[双阶构造](gamma_sondow_optimalorder_zh.md)的 \(F,B_h,E,k,m,b\)。记
\[
 H=(2B_h v^k+2E v^h)((b+1)t^{m-1}-bt^{2m-1}),\qquad
 F_+=F,\quad F_-=H-F .
\]
两者都严格正，因为 \(F_k<2v^k\) 在开正方形内成立，当 \(0<u<v\) 时其正的 \(u^k\) 项严格小于 \(v^k\)。记
\[
 I(F_+)=B_h\gamma-R_N,\quad I(H)=W_N\le U_N,\qquad
 U_N=e^{-(\epsilon+o(1))T_N}
\]
其中上界为[前篇](gamma_sondow_unitthreshold_zh.md)的显式有理数。于是 \(I(F_-)=-B_h\gamma+R_N+W_N\)。

## 一个只需有理运算的选择

取 \(0<\delta<\epsilon/2\)，\(L=\lfloor e^{\delta T_N}\rfloor\)，也可用对数等价的整数序列并要求 \(L_{N+1}/L_N=e^{o(T_N)}\)。抽屉原理给出 \(1\le l\le L\) 和整数 \(a\)，满足
\[
 |lR_N-a|\le 1/L.
\]
可直接对有理数 \(R_N\) 使用连分数。令 \(d=lR_N-a\)。

若 \(|d|\ge 2LU_N\)，则在 \(d>0\) 时给 \(l F_+\) 加积分为 \(d\) 的对角分子，在 \(d<0\) 时给 \(l F_-\) 加积分为 \(-d-lW_N\) 的对角分子。两种修正都至少为 \(LU_N\)，分母整除 \(D_N\)，因此[非负对角修正](gamma_sondow_diagonalsmall_zh.md)适用。所得分子属于 \(\mathcal P_N\)，积分为
\[
 |lB_h\gamma-a|\le 1/L+LU_N .
\]

若 \(|d|<2LU_N\)，则
\[
 |lB_h\gamma-a|\le3LU_N .
\]
假如从某处起总是出现这一情形，令 \(r=B_{h(N+1)}/B_{h(N)}\)，由前篇 \(r\) 为 \(e^{o(T_N)}\) 的整数。两次逼近给出
\[
 |l_N a_{N+1}-r l_{N+1} a_N|
 \le 3L_N L_{N+1}(U_{N+1}+rU_N)=o(1).
\]
左侧为整数，故 \(a_N/(l_N B_h)\) 最终恒定，极限为有理数。若 \(\gamma\) 无理，必有无穷多个次数进入第一种情形，得证。

这里没有排除从某处起所有逼近都落入第二种情形。判据的作用是把有理项为整数时的最优阶问题归结为一个具体的有理数比较。
