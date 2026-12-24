# 用短区间光滑数估计减少剩余对数

取 \(17/30<\theta<1,\ 1/2<\alpha<1\)。若
\[
 \log(1/\alpha)<\lambda<\frac{1-\theta}{3-2\theta},
\]
则令 \(J=\lfloor N^\theta\rfloor,\ d=\lceil\lambda J\rceil\)，可得整数 \(S>0,A,b_p\)，使
\[
 0<S\gamma-A+\sum_{p\le N^\alpha} b_p\log p
 \le\exp\{(-(1-\theta)+(3-2\theta)\lambda+o(1))J\log N\}.
\]
例如 \(\theta=0.57,\ \alpha=0.80,\ \lambda=0.225\) 给出右端小于 \(e^{-0.01J\log N}\)。

由 [Younis 定理 1.1](https://arxiv.org/pdf/2409.05761#page=2)，在[单素数修正](gamma_jacobi_isolate_zh.md)用到的每个区间中，非 \(N^\alpha\) 光滑的整数个数一致为 \((\log(1/\alpha)+o(1))J\)。事实上取固定 \(\theta'\in(17/30,\theta)\)，则区间长度大于左端点的 \(\theta'\) 次幂。长区间内非光滑数密度由唯一大素因子及 Mertens 素数倒数和直接得到。故每个区间内需删去的点不超过 \(d\)。

由[节点递推](gamma_jacobi_roots_zh.md)，系数代价的对数至多 \((\lambda+o(1))J\log N\)。积分核在 \(J-d-1\) 以上的阶数带来 \(-((1-\theta)(1-\lambda)+o(1))J\log N\)。相邻两个块配成权重和为零的差，额外乘数至多 \(\binom{N+d}d\)，其对数为 \(((1-\theta)\lambda+o(1))J\log N\)。余下清分母与求和的代价为 \(O(J+\log N)\)。合并即得结论。

[有限检查](check_gamma_jacobi_isolate.py)取三组独立参数，检查 483 个单素数修正项及合成后的整性。计算没有检验短区间定理的渐近门槛，也没有排除小素数对数。

