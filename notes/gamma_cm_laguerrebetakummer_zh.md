# 有理 beta 参数的对数与有理部分

对[有限参数比较](gamma_cm_laguerrebetafiber_zh.md)，取 \(M=n+1/b,\ a=nb+1\)，其中 \(b\ge2\)，\(\zeta=\exp(2\pi i/b)\)。有
\[
 H_M-\log M
 =R_{n,b}+\sum_{j=1}^{b-1}\zeta^{-j}\log(1-\zeta^j)-\log a,
 \qquad R_{n,b}=\sum_{k=0}^n\frac{b}{kb+1}.
\]
各对数取主值。由调和递推，只需验证 \(H_{1/b}\)。在
\(-\log(1-\rho\zeta^j)\) 的展开中用权 \(\zeta^{-j}-1\) 求和，筛出下标为 1 和 0 模 b 的差；令 \(\rho\uparrow1\) 即得
\(H_{1/b}=b+\sum_{j=1}^{b-1}(\zeta^{-j}-1)\log(1-\zeta^j)\)。
再用 \(\sum_{j=1}^{b-1}\log(1-\zeta^j)=\log b\) 即证。

## 有限素数的平移系数

对素数 \(\ell\mid b\)，在分圆域中以 \(v_\ell(\ell)=1\) 归一化。对数各自变量的赋值带权和为
\[
 \sum_{j=1}^{b-1}\zeta^{-j}v_\ell(1-\zeta^j)-v_\ell(a)
 =-1/(\ell-1).
\]
事实上只有阶数为 \(\ell^k\) 的单位根有贡献，赋值为 \(1/\varphi(\ell^k)\)，相应本原根的倒数之和在 \(k=1\) 时为 \(-1\)，更高时为零。若 \(\ell\nmid b\)，系数为 \(-v_\ell(a)\)。特别地 \(3\mid b\) 时，归一化的 3 处系数恒为 \(-1/2\)。

若将这一公式解释为二进 Kummer 惯性作用，还必须乘上当地的分歧指数。对奇 \(\ell\mid b\)，该指数为 \(\varphi(\ell^{v_\ell(b)})\)，故乘积为 \(-\ell^{v_\ell(b)-1}\)，始终为二进单位。这里要在使全部系数固定的分圆域上计算。因该域随 b 变化，不能据此直接使用一个固定的比较系统。

## 分母

若 b 被不超过 n 的所有素数整除，各 \(1+kb\) 两两互素，因为共同因子与 b 互素并整除两个下标的差。因此
\[
 \operatorname{den}(R_{n,b})=\prod_{k=1}^n(1+kb),\qquad
 \log\operatorname{den}(R_{n,b})=n\log b+\log(n!)+O(\log(2n)/b).
\]
特别取 \(b=n!\) 时为 \(n^2\log n+O(n^2)\)。实端连接常数与欧拉常数之差仍为 \(1/(2M)+O(M^{-2})\)。这是该参数选择下的高度代价。
## 一般分母的下界

更一般地取 \(M=n+r/b\)，\(1\le r<b,\ (r,b)=1\)。上述公式把 \(1+kb\) 换成 \(r+kb\)，根系数换成 \(\zeta^{-jr}\)，最后的 a 换成 \(nb+r\)。记对应有理部分为 R。对 \(n,b\to\infty\)，一致有
\[
 \log\operatorname{den}(R)\ge(1-o(1))n\log b .
\]
证明取 \(\prod_{k=1}^n(r+kb)\)，其对数至少 \(n\log b+\log(n!)\)。所有 \(p>n\) 的素数幂因子完整保留在分母中，因为最多命中一个下标，且不会命中 k=0。对 \(p\le n\) 且 \(p\nmid b\)，每个 \(p^j\) 最多命中 \(\lfloor n/p^j\rfloor+1\) 次，故去掉这些小素数的总代价至多
\[
 \log(n!)+\pi(n)\log((n+1)b).
\]
减去后由 \(\pi(n)=O(n/\log n)\) 得结论。特别地，这个有理部分的对数高度与实端误差的负对数之比趋于无穷。

