# 两尺度最小倍数的分素数估计

对[二次指数插值](gamma_ein_gauss_cost_zh.md)的 \(C_*(D,k)\)，取 \(100\sqrt k\le D=o(k)\)。每个固定素数 \(p\) 满足
\[
 \frac{1}{2p(p-1)}\le \liminf\frac{v_p(C_*)}k
 \le\limsup\frac{v_p(C_*)}k\le \frac{1}{p(p-1)}.
\]
其中 \(p=2\) 的下界也适用。

## 热算子给出的下界

将 \(x^d e^{-jx-lx^2}\) 对应到多项式 \(f(t)\) 上的泛函
\[
 (-1)^d\sum_{s\ge0}\frac{(-l)^s}{s!} f^{(d+2s)}(j).
\]
用 \(f=t^n\) 测试即得到原点第 \(n\) 阶导数乘 \((-1)^n\)。取 \(a=\lfloor(k-1)/p\rfloor,\ f=(t^p-t)^a\)。若 \(n=d+2s\)，则
\[
 v_p(f^{(n)}(j)/s!)\ge
 \max(0,a-n)+v_p(n!)-v_p(s!).
\]
这是因为在 \(j\) 处展开时至少 \(a-n\) 个因子取常数项。由 Legendre 公式，右端至少为
\[
 \max(0,a-n)+\frac{n}{2(p-1)}-O_p(\log k)
 \ge \frac{a}{2(p-1)}-O_p(\log k).
\]
该界完全不依赖 \(d\)。

对 \(H\) 的第一次尺度用[Beta 积分](gamma_ein_scalar_cost_zh.md)，估值至多为 \(v_p(2)\)。第二次尺度的每个非零贡献来自 \(n=2j\ge a\)，故 \(v_p((2j)!/(j\,j!))\ge a/(2(p-1))-O_p(\log k)\)。两者不会相消。这给出下界，且并不要求 \(D=o(k)\)。

## 缩短内层插值

沿用[两层构造](gamma_ein_gauss_cost_zh.md)。固定 \(p\) 后 \(r=\lceil k/p\rceil\)。内层只需
\(N=\lceil r/2\rceil+O_p(\log k)\)，取对数项的常数充分大。事实上
\[
 v_p(i!/a!)\le r/(2(p-1))+O_p(\log k),\quad
 v_p((2n+\epsilon)!/n!)\ge n/(p-1)-O_p(\log k)
\]
对所需 \(i<r,\ a=\lfloor i/2\rfloor,\ N\le n\le k\) 成立。因此高阶同余仍有效。内层的成本中，原先的 \(v_p(r!)\) 可用上述第一项代替，剩余成本至多 \(N/(p-1)+O_p(\sqrt k\log k)\)。加上目标导数所需的最小公倍数仍有 \(v_p(C_*)\le r/(p-1)+o(k)\)。

## 对全部素数的推论

令 \(S=\sum_p\log p/(p(p-1))\)。则
\[
 1+S/2\le\liminf\frac{\log C_*}k
 \le\limsup\frac{\log C_*}k\le1+S.
\]
下界先固定有限个素数，其余用 \(p<k\) 的奇素数整除性。上界对固定有限集用缩短的内层构造，其余用原构造。原估计中 \(O(\sum_{p<\sqrt k}\sqrt{k/p}\log k)=o(k)\)，故剩余尾部可统一控制，再令有限集扩大。
