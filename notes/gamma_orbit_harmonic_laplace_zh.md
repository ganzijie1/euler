# 素数之和控制消失阶

令 \(q_1,\ldots,q_s\) 为不同正整数，\(S=\sum q_i\)。在[线性消失阶问题](gamma_orbit_harmonic_casorati_zh.md)中有
\[
 \operatorname{ord}_{1/T}\left(R_0+\sum_i R_i\widehat h(T/q_i)\right)
 \le (S(D+1)+1)(D+2)
\]
当各个 \(R_i\) 的次数至多 \(D\) 且不全为零。下面先给出此界，再用它说明其限制。

对严格负次部分取形式 Borel 变换 \(T^{-j-1}\mapsto z^j/j!\)。则 \(\widehat h(T/q)\) 变为
\[
 g_q(z)=\frac{q}{1-e^{-qz}}-\frac1z-\frac q2 .
\]
这是 Bernoulli 数生成函数的直接结果。乘以 \(T\) 后的负次部分变为求一次导数。故所得函数为 \(\sum_i R_i(\partial_z)g_{q_i}(z)\)。若有非零 \(R_i,\ i\ge1\)，取相应最大 \(q_i\)，则在 \(2\pi\mathrm i/q_i\) 有不可消去的极点，最高导数贡献最高极点阶。乘以
\[
 z^{D+1}\prod_i (1-e^{-q_i z})^{D+1}
\]
后为非零指数多项式，频率在 \(0,-1,\ldots,-S(D+1)\)，各多项式次数至多 \(D+1\)。其零点阶小于 \((S(D+1)+1)(D+2)\)，由常系数微分方程唯一性可见。得到上式。但 \(D^2\) 代价限制了应用。

## 将共同的 \(1/z\) 项单独消掉

若 \(\sum_i R_i=0\)，则负次部分的 Borel 变换已经是 \(e^{-z}\) 的有理函数。去掉上述 \(z^{D+1}\) 因子，剩余分子是次数至多 \(S(D+1)\) 的普通多项式。因此
\[
 \operatorname{ord}_{1/T}\left(R_0+\sum_iR_i\widehat h(T/q_i)\right)
 \le S(D+1)+1.
\]
特别地，对函数组 \(1,h(T/q_i)-h(T)\) 可以把消失阶常数控制为 \(O(S)\)。

## 一般情形也有线性界

记原关系为 \(G(T)\)，设 \(A=\sum_{i\ge1}R_i\ne0\)。考虑
\[
 G_*(T)=A(T/2)G(T)-A(T)G(T/2).
\]
新组合的函数倍率属于 \(\{q_i,2q_i\}\)，和至多 \(3S\)，系数次数至多 \(2D\)，且函数项的系数之和恒为零。取 \(R_i\ne0\) 中最大的 \(q_i\)，则倍率 \(2q_i\) 的系数仅为 \(-A(T)R_i(T/2)\ne0\)。因此可用前面的线性界，
\[
 \operatorname{ord}_{1/T}G-D\le
 \operatorname{ord}_{1/T}G_*\le3S(2D+1)+1.
\]
合并 \(A=0\) 及纯多项式情形，统一可取 \(Z(D)=7S(D+1)\)。这里无需各倍率互素。
