# 混合函数在 1 的除法与整数矩

这些是研究推导，未经独立审稿，未证明欧拉常数无理。上一路线见 [两端插值与算术比较](gamma_dwork_report_zh.md)。

## 这条路线提供了什么

设 \(G(z)=\int_0^\infty e^{-t}/(z+t)\,dt\)。从 [Fischler–Rivoal 混合函数猜想](https://arxiv.org/pdf/2301.13518#page=6) 的欧拉常数特例出发，对 \(e^z\log z/(z-1)\) 作正积分分解。消去 Gompertz 常数后，对满足 \(Q(0)=0,\ Q(1)=b\) 的整数多项式有
\[
 \int_0^1 (Q'-Q)G(1-x)\,dx
 =-b\gamma+\int_0^1\frac{b-Q(x)}{1-x}\,dx .
\]
右边第二项有理。[混合除法](gamma_mixed_division_zh.md)给出推导和最小变号数时的下界。

若能构造无穷多个这样的非零积分，使清除有理部分分母后仍趋于零，则可证明无理性。以下结果计算了全部允许值的间距，并说明若只按间距选取最近的数，还需要独立证明其非零性与足够快的衰减。

## 参数

取 \(\deg Q\le n,\ x^u\mid Q,\ (1-x)^v\mid Q'-Q\)，其中 \(u\ge1\)。要求 \(Q'-Q\) 正交于次数小于 \(s\) 的多项式，均采用常权。记
\[
 L=\operatorname{lcm}([s+1,n-u]\cup[s+u+1,n]).
\]

当 \(n\ge u+s+\max(1,2v)\)，端值可取所有 \(v!\) 的倍数，指定端值后积分恰好遍历
\[
 b(H_s+H_{s+u}-\gamma)+L^{-1}\mathbb Z .
\]
当 \(v\ge1,\ n=u+s+2v-1\)，最小正端值变成
\[
 v!\frac{\gcd(u,s+v)}{\gcd(u,s+v,\operatorname{lcm}(1,\ldots,v))}.
\]

## 证明和核验

- [单端点的整格](gamma_mixed_lattice_zh.md)与[分母代价](gamma_mixed_den_zh.md)处理 \(u=1,v=0\)。[核验 216 组](verify_gamma_mixed_lattice.py)。
- [两个区间的通式](gamma_mixed_window_zh.md)处理一般 \(u\) 及 \(v=0\)。[核验 1344 组](verify_gamma_mixed_window.py)。
- [Beta 矩子式](gamma_mixed_beta_steps_zh.md)和[逐层排序](gamma_mixed_beta_sort_zh.md)处理一般齐次情形。[核验 3000 组](verify_gamma_mixed_beta.py)。
- [整数端值](gamma_mixed_endpoint_zh.md)和[临界次数](gamma_mixed_boundary_zh.md)计算非零端值，并给出基本次数界。[核验 1680 组](verify_gamma_mixed_boundary.py)。

这些核验比较有限个矩阵与公式，未使用 \(\gamma\) 的小数展开。

后续见[二重极点与整数修正](gamma_double_report_zh.md)。
