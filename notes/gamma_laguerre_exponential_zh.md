# 由调和数矩阵得到的实代数无理逼近及其局部剩余

给定 \(p=2\) 或 \(p\equiv2,3\bmod5\) 的素数，取 \(d=n+1=2p^a,\ m=n+2,\ L=\sqrt m\)。令 \(\tau_1<\tau_2<\cdots\) 为[有理矩阵](gamma_laguerre_pencil_zh.md)位于 \(\gamma\) 右侧的特征根。选 \(r\) 为不超过 \(\rho L/(4\pi\log m)\) 的最大 \(p\) 幂，\(\rho\) 来自[解析相位](gamma_laguerre_phase_zh.md)。则对于充分大的 \(a\)，实代数数
\[
 Z_n=\sum_{j=1}^r(-1)^{j-1}\binom rj\tau_j
\]
满足
\[
 |Z_n-\gamma|\le \exp(-c_p\sqrt n/\log n),
 \qquad v_p(Z_n)=-a,
 \qquad [\mathbb Q(Z_n):\mathbb Q]\text{ 为偶数}.
\]

## 误差

令 \(R=\rho/\log m\)，步长 \(\Delta=\pi/L\)。在 \([0,r\Delta]\)，由半径 \(R/2\) 的柯西估计，
\[
 |f_m^{(r)}|\le 2R\,r!(2/R)^r.
\]
因为整数组合的权重和为一，误差的绝对值就是 \(f_m\) 在零点的第 \(r\) 阶前向差分绝对值。反复用微积分基本定理，得到上界
\(2R(2r\Delta/R)^r\le2R\,2^{-r}\)。由 \(r> R/(4p\Delta)\) 即得结论。

## 局部剩余

在任意 \(p\) 进嵌入下，[特征多项式分块](gamma_laguerre_local_zh.md)给出每个 \(p^a\tau_j\) 为单位，且剩余为 \(y^2-y-1\) 的根。因 \(r\) 为 \(p\) 幂，中间所有二项式系数均被 \(p\) 整除，故 \(p^a Z_n\) 的剩余等于 \(p^a\tau_r\) 的剩余，属于 \(\mathbb F_{p^2}\setminus\mathbb F_p\)。于是每个局部剩余次数都为偶数，故全局次数为偶数。

若 \(\gamma=u/v\) 有理，则非零代数数 \(p^a(v Z_n-u)\) 在所选实嵌入下以同类速度趋于零。这与局部单位性质相容。要用乘积公式排除有理性，还需控制所有其他分母以及所有其他共轭的乘积。

[固定圆盘的改进](gamma_laguerre_fixed_zh.md)将差分阶数提高到 \(r\asymp_p\sqrt n\)，实误差界改进为 \(\exp(-c_p\sqrt n)\)。

## 小系数版本

当 \(p=2\) 时，对任何整数权重，只要权重和为一，\(2^a\) 倍的组合的剩余必在 \(\mathbb F_4\setminus\mathbb F_2\)。因为只可能是二次方程的两根，而两个计数模 2 之和为一。可以将所有单个系数限制在 \(0,\pm1\)。

具体地，取 \(N=\lfloor\rho L/(4\pi)\rfloor\)，把 \(\{0,\ldots,N\}\) 的子集按 \(0\le k<r\) 的幂和分类，其中 \(r=\lfloor c\sqrt{N/\log N}\rfloor\)。类数至多 \(\prod_{k<r}(1+(N+1)N^k)<2^{N+1}\)，只要 \(c\) 足够小。取两个不同同类子集的指标多项式相减，除去最低单项式并调整符号，得到 \(D(X)=1-\sum_{j=1}^N a_j X^j\)，\(a_j\in\{0,\pm1\}\)，且 \((1-X)^r\mid D(X)\)。因此这些权重之和为一，且正次数小于 \(r\) 的幂和皆零。把 \(f_m\) 在零点的泰勒展开代入，
\[
 \left|\sum a_j\tau_j-\gamma\right|\ll N4^{-r}
 \le\exp(-c' n^{1/4}/\sqrt{\log n}).
\]
代价是较慢的误差衰减，优点是权重一范数至多 \(N\)。

## 数值样本

对 \(n=127,255,511,1023,2047\) 取右侧最近八根，按八阶二项式权重组合。由[矩阵程序](../check_gamma_laguerre_inertia.py)的双精度广义特征值算得绝对误差依次约为 \(4.23\cdot10^{-5},6.11\cdot10^{-6},7.86\cdot10^{-7},8.06\cdot10^{-8},8.00\cdot10^{-9}\)。这是固定阶样本，不能检验随 \(n\) 提高差分阶数时的渐近误差。
