# 直接逼近欧拉常数的两尺度函数

令 \(m\ge2,\ U=e^{-x}\)，
\[
 H_m(x)=m\operatorname{Ein}(x)-\operatorname{Ein}(x^m).
\]
正实轴上 \(H_m(x)\to(m-1)\gamma\)。取 \(200\sqrt k\le D\le k\)，令 \(C_m(D,k)\) 为使
\[
 C H_m(x)+B(x,U)=O(x^k)
\]
可由某个总次数至多 \(D\) 的整系数 \(B\) 实现的最小正整数 \(C\)。则
\[
 \log C_m(D,k)=k\log(k/D)+O_m(k).
\]
同样适用于 \(H_m\) 减任一固定有理数，常数可依赖该有理数。

上界仍用[积分的插值表示](gamma_ein_scalar_cost_zh.md)。\(n![x^n]\operatorname{Ein}(x^m)\) 在 \(n=mj>0\) 时为 \((-1)^{j-1}n!/(j\,j!)\)，分母至多为 \(j\)，其他阶为零。

对下界，取 \(p>m\) 且 \(p\le(k-1)/D\)，置
\[
 l=\lceil\log_p k\rceil,\quad b=8p(l+1),\quad
 a=\lfloor(k-1-b)/p\rfloor,\qquad f(t)=t^b(t^p-t)^a.
\]
若 \(a\le D\) 则直接使用平凡界 \(v_p(C)\ge a-D\)。否则 \(B\) 对应的导数值都被 \(p^{a-D}\) 整除。第一次尺度的贡献为
\[
 -m\int_0^1 f(t)\,dt/t
 =\frac{(-1)^{a+1}m(p-1)^a a!}{\prod_{i=0}^a(a+b+(p-1)i)},
\]
估值至多为零。

第二尺度对应的每个非零项都满足 \(k>n=mj\ge b\)。由 Legendre 公式，
\[
 v_p(n!/(j\,j!))\ge\lfloor n/p\rfloor-\lfloor j/p\rfloor-v_p(j)
 \ge n/(2p)-1-l>0 .
\]
因此第二尺度不能抵消第一尺度的最低估值。得
\[
 v_p(C)\ge\lfloor(k-1)/p\rfloor-D-8(l+1).
\]
误差按素数加权和为 \(O(k)\)，因为 \(k/D\le\sqrt k\)。这就给出结论。

这里辅助函数只含 \(x,e^{-x}\)，允许 \(e^{-x^m}\) 作为额外坐标时，测试多项式在该坐标上的整除性需要另行证明。
