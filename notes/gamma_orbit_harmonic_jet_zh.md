# 要求各阶导数均为整数值时的代价

沿用[最高系数估计](gamma_orbit_harmonic_lead_zh.md)的记号。若 \(R\in I_n\) 次数为 \(n\)，且对 \(1\le l\le b\) 均有 \(D^lW(E)R\in I_{n-l}\)，则
\[
 \log |r_n|\ge(n-b)\log b-O(n).
\]
这里 \(1\le b\le n\)。这组条件比仅要求第 \(b\) 阶输出整数值更强。它们是额外的整性条件，尚不能由 Padé 矩消失推出。

取 \(d=n-b,\ n/b<p\le n,\ j=\lfloor d/(p-1)\rfloor<b\)。对每个 \(0\le l\le j\)，使用前篇局部换元，截断到相同的 \(d\) 次。此时 \(l=0\) 的条件自动成立。乘以 \(A(y)^{-l}\) 并去掉相应单位因子，得到
\[
 w_d((1+z^{p-1}/p)^{l+\epsilon} S_*(z))\ge-h-\epsilon .
\]
换元和 \(S_*\) 均与 \(l\) 无关。按 \((-1)^{j-l}\binom jl\) 相加，左侧所考察的级数变为
\[
 (z^{p-1}/p)^j(1+z^{p-1}/p)^\epsilon S_*(z).
\]
在 \(j(p-1)\) 次取系数即得 \(v_p(r_n)\ge j-h-\epsilon\)。求和得到下界。特别地，当 \(b=\lfloor\sqrt n\rfloor\) 时，对全体导数逐一清分母给出的 \(n\log b+O(n)\) 与这里的下界相差 \(O(n)\)，由[统一代价](gamma_orbit_harmonic_derivative_cost_zh.md)中逐素数的共同上界可知。
