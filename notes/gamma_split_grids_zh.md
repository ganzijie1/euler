# 分散有理点分母的 Gamma 乘积

沿用[对称求导公式](gamma_grid_derivative_zh.md)，记 \(d=2m,\ M=\operatorname{lcm}(1,\ldots,d)\)。对每个素数 \(p\le d\) 取 \(P_p=p^{\lfloor\log_p d\rfloor}\)。取整数 \(T\ge d^2\)。选择
\[
 1\le c_p<P_p,\quad c_p(M/P_p)\equiv1\bmod P_p,\qquad
 c_0=(1-\sum_p c_p M/P_p)/M.
\]
由中国剩余定理 \(c_0\) 为整数，且 \(1\le-c_0\le\pi(d)\) 对 \(d\ge4\) 成立。置
\[
 w_j=\frac{(-1)^{j-1} M(m!)^2}{j(m-j)!(m+j)!},\quad
 B(Q)=\prod_{j=1}^m\left(\frac{\Gamma(1-j/Q)}{\Gamma(1+j/Q)}\right)^{T w_j},
 \quad G=B(T)^{c_0}\prod_p B(TP_p)^{c_p}.
\]
所有指数均为整数。设 \(D(Q)\) 为原求导公式把网格分母改为 \(Q\) 后的对数结果，允许其系数为有理数。则 \(\log B(Q)=(TM/Q)D(Q)\)。故在 \(\log G\) 中，线性项的系数恰为 \(c_0M+\sum c_pM/P_p=1\)。

对于 \(Q\ge T\)，原余项给出
\[
 D(Q)-\gamma=(-1)^{m+1} K Q^{-d}(1+O(1/m)),\qquad
 K=(m!)^2\zeta(d+1)/(d+1).
\]
各项同号，而 \(P_p>\sqrt d\)，故除首项外的总贡献绝对值相对于首项不超过 \(2\pi(d)d^{-d/2}\)。从而
\[
 \log G-\gamma=(-1)^{m+1}c_0 M K T^{-d}(1+O(1/m)).
\]
例如 \(T=d^2\) 时，所有单点分母不超过 \(d^3\)，指数绝对值至多 \(d^3M\)，共 \(O(d^2/\log d)\) 个因子，且
\[
 \log|\log G-\gamma|=-d\log d+O(d).
\]
合并后的分母仍可能很大。这个估计只控制每个点的分母。若 \(\gamma=a/b\)，则 \(|G^b-e^a|\) 也具有上述对数渐近，仍需定量分离。
