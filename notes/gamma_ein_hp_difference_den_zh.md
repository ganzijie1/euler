# 差分阶数较大时的最简分母

沿用[高阶差分](gamma_ein_hp_differences_zh.md)，令 \(N=n+k\)，
\[
 U=N!\Delta^k Q_n=\sum_{j=0}^n\binom nj\frac{N!}{(k+j)!},
 \quad V=N!\Delta^k P_n,\quad b=\operatorname{den}(V/U).
\]
则 \(U\) 为正整数，且
\[
 V=2H_N U-K,\qquad K\in\mathbb Z .
\]
确实，逐项写 \(p_m=2H_m q_m-k_m\)，其中 \(k_m\) 为整数。差分中对应下标 \(m\) 的因子含 \(N!/m!\)，可逐项清去 \(H_N-H_m\) 的全部分母。

令 \(D_N=\operatorname{den}(2H_N)\)，则
\[
 \frac{D_N}{\gcd(D_N,U)}\mid b,\qquad b\mid D_N U.
\]
第一式来自 \(bV=bU(V/U)\in\mathbb Z\)。由此
\[
 |\log b-\log D_N|\le\log U\le n\log N+n/(k+1).
\]
末式用 \((k+j)!\ge k!(k+1)^j\)。由[调和分母渐近](gamma_ein_hp_den_zh.md)，只要 \(k/(n\log(n+2))\to\infty\)，就有 \(\log b\sim N\)。这也包括临界位置的全部稀疏下标。

## 临界位置还需多少抵消

取 \(k/n^2\to c_*\)，记修正项相对差为 \(\delta=|1-e C_k/D_k^{\rm int}|\)，其中 \(D_k^{\rm int}\) 表示前文的正积分。则
\[
 b|B_{n,k}-\gamma|
 =\delta\,\exp(k\log k+o(k)).
\]
因 \(\log D_k^{\rm int}=-n\log n+O(n)\)，而 \(1\le k!A_k\le\exp(n/(k+1))\)，合并分母估计和 Stirling 公式便得等式。故若要沿此路线得到趋于零的非零整数线性形式，就必须在一条无穷子列上出现
\[
 0<\delta\le\exp(-(1-o(1))k\log k).
\]
反过来，如果某个固定 \(\epsilon>0\) 能在无穷多个此类位置给出 \(0<\delta\le\exp(-(1+\epsilon)k\log k)\)，即可证明无理性。上述两种精度均远高于前文对临界阶的定位精度。

[精确计算](verify_gamma_ein_hp_difference_den.py)对 \(n+k\le150\) 的全部 11476 对非负整数检查两个整除式、\(U\) 的正和公式以及 \(K\) 的整性。

## 精确消去修正项的限制

令 \(L\) 为作用于下标序列的任意有限代数系数线性组合，包括不同起点和阶数的差分。把 \(S_m=s_m/m!\) 也按相同方式归一化。由留数公式
\[
 L(T_m/m!)=L(Q_m)\operatorname{Ein}(1)-L(S_m)e^{-1}-L(P_m).
\]
由 \(e,\operatorname{Ein}(1)\) 在代数数域上的[代数独立性](gamma_ein_value_orbit_zh.md)，左端为零当且仅当右侧三个系数全为零。这会使目标分母 \(L(Q_m)\) 同时消失。更一般地，把 \(\operatorname{Ein}(1),e^{-1}\) 换成两个相互独立的形式变量，则所有修正项之间的代数关系恰是这个仿射线性参数化的恒等关系。由线性消元，其关系理想由仿射一次关系生成。
