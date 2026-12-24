# 限制输出分母时的权重增长率

取 \(s=1,\ \rho=3+\sqrt8\)，令 \(D_n=\operatorname{lcm}(1,\ldots,\lfloor cn\rfloor)\)，其中 \(c>0\) 固定。在[最小权重](gamma_quadrature_cost_zh.md)的定义中允许输出 \(b\in D_n^{-1}\mathbb Z\)，最小代价记为 \(J_n\)。取充分大的固定节点分母指数。则
\[
 \limsup_{n\to\infty}J_n^{1/n}=
 \begin{cases}
 1 & \gamma\in\mathbb Q,\\
 \max(1,\rho e^{-c})&\gamma\notin\mathbb Q .
 \end{cases}
\]

## 指定分母的局部解

设 \(p^h\Vert D_n\)。沿用[局部矩解](gamma_quadrature_surjection_zh.md)，在 \(p\le n+1\) 时原网格选为 \(i/p^{1+\lfloor\log_p n\rfloor}\)。在 \(p>n+1\) 时原矩解在 \(i/n\) 上，另用 \(i/p\) 做下标 2 的插值修正。两种情形都改用 \(y=1/(p^h-1)\) 作为插值目标点。该点在 \(p\) 处整，且 \(R_2(y)=p^{-h}\)，故插值误差赋值为 \(-h\)。原输出赋值至少 \(-1\)，所以足以修正到 \(b\)。对于 \(p\nmid D_n\) 沿用原证明。全部新节点分母至多 \(cn\)。

由[整数化](gamma_quadrature_round_zh.md)及 Chebyshev 估计，
\[
 1+\frac{\rho^n}{D_n}\|D_n\gamma\|_{\mathbb R/\mathbb Z}
 \ll J_n\ll e^{o(n)}+\frac{\rho^n}{D_n}\|D_n\gamma\|_{\mathbb R/\mathbb Z}.
\]
这里 \(\|x\|_{\mathbb R/\mathbb Z}\) 为到最近整数的距离。

## 上极限

由素数定理 \(\log D_n=cn+o(n)\)。若 \(\gamma\) 有理，到最近整数的距离最终恒为零。若无理，该距离的 \(n\) 次方根上极限必为 1。否则有固定 \(\delta>0\) 使距离最终至多 \(e^{-\delta n}\)。记 \(a_n\) 为最近整数，\(u_n=D_{n+1}/D_n\) 是至多 \(\lceil c\rceil\) 个 \(O(n)\) 大小整数的乘积的因子。因此
\[
 |a_{n+1}-u_na_n|\le e^{-\delta(n+1)}+u_ne^{-\delta n}<1
\]
最终成立。这个整数只好为零，从而 \(a_n/D_n\) 最终为常数，极限有理，矛盾。结合权重估计得证。

特别地，\(c=1\) 时只需研究一个完全由有理数定义的最优化问题。若能证明其权重的 \(n\) 次方根上极限大于 1，就能证明欧拉常数无理。设定 \(c\ge\log\rho\) 时，两种情形给出相同上极限。
