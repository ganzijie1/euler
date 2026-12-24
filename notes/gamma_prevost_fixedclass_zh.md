# 固定所有层的 Kummer 类后，实端极限的自由度

给定正有理数 \(z\)，记 \(e_p=v_p(z)\)。可用[互素调和和](gamma_prevost_sieve_zh.md)构造一列总权重为 1 的有理组合，满足

- 所有对数的合计恒为 \(-\log z\)。
- 其余有理部分在每个固定素数处都趋于零。
- 实端趋于 \(\gamma\)。若再允许一次二阶差分的整数倍，实端极限可为任意给定实数，同时前两项保持不变。

## 固定对数

设 \(S\) 逐步包含所有素数，开始就含 2 及 \(z\) 的全部素因子。写 \(Q=\prod_{p\in S}p,\ d=Q^m\)，\(E_p\) 表示 \(d\mapsto pd\)。取
\[
 W_S(d)=\left(1+\sum_{p\in S}
 (e_p-m-p/(p-1))(E_p-1)\right)T_S(d).
\]
由互素调和和公式，\(T_S(d)\) 中的 \(\log p\) 系数为 \(-m-p/(p-1)\)，而 \((E_p-1)T_S\) 的对数项为 \(-\log p\)。于是 \(W_S(d)=A_S(d)-\log z\)，其中 \(A_S\) 有理。

对固定 \(S\)，实端误差为 \(O_{S,z}((1+m)d^{-2})\)。对 \(p\in S\)，先做[单素数算子](gamma_prevost_paths_zh.md)的配对。所有所用下标都是 \(d\) 的整数倍，其有理部分的赋值至少 \(m+2\)。其余算子与上式系数在固定 \(S,z\) 时至多损失固定阶数，因 \(m\) 为整数。故 \(v_p(A_S(d))\ge m-O_{S,z}(1)\)。

## 调整极限

取 \(Z_S(d)=(E_2-1)^2T_S(d)\)。该组合没有对数，权重和为零，且对所有 \(p\in S\) 仍有 \(v_p(Z_S(d))\ge m-O_S(1)\)。由[误差方向](gamma_prevost_sieve_zh.md)，固定 \(S\) 时
\[
 Z_S(d)\sim-\frac{\mu(Q)}{12Qd^2}(1-1/4)^2.
\]
给定实数 \(c\)，在 \(m\) 充分大时取最接近 \((c-W_S(d))/Z_S(d)\) 的整数 \(b\)，即有
\[
 |W_S(d)+b Z_S(d)-c|\le |Z_S(d)|/2.
\]
整倍修正不会降低各处赋值下界。逐步扩大 \(S\) 并令 \(m\) 充分大，即得结论。若 \(c\ne\gamma\)，修正倍数的大小为 \(\asymp_c Qd^2\)，这一增长值得注意。

## 对固定直线的含义

取 \(z=3\)，由[三处惯性的 Kummer 作用](gamma_kummer_limit_zh.md)，对数部分在任意有限扩张上仍有非零平移。以上构造将对数部分逐层完全固定，且有理部分在每个固定素数处趋于零。实端仍可产生零值。[固定直线判据](https://raw.githubusercontent.com/openai/math/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex)适用于同一个有相容呈示的系统。此处变化的有理部分相当于在固定系统上更换 de Rham 向量，实极限与局部极限没有给出同一个代数向量。
## 几乎全部分母仍被保留

令 \(P=\max S,\ X=P d Q\)，\(S\) 递增覆盖所有素数，\(m\to\infty\)。对任意整数 \(b\)，有
\[
 \log\operatorname{den}(A_S(d)+bZ_S(d))\sim X.
\]
固定 \(0<\delta<1\)。对 \(\delta X<l<X\) 的素数，\(P\) 充分大时 \(l>4dQ\)，故任何 \(Z_S(d)\) 的整数倍都不会干涉该素数。使用[互素调和和](gamma_prevost_sieve_zh.md)，每个 \(T_S(pd)\) 的求和中 \(l\) 的倍数 \(lh\) 满足 \(h<1/\delta\)。因固定范围内的全部素数最终属于 \(S\)，与 \(Q\) 互素要求 \(h=1\)。得
\[
 l\frac{\varphi(Q)}Q (A_S(d)+bZ_S(d))
 \equiv\sum_{\substack{p\in S\\pdQ>l}}(e_p-m-p/(p-1))\pmod l.
\]
此和非空，含 \(p=P\)，且所有项严格负。乘 \(\varphi(Q)\) 后为非零整数，绝对值为 \(O_z(Q|S|(m+1))=o(l)\)。于是这些素数全部进入分母。上界由 \(\varphi(Q)^2 L_X\) 给出。用素数定理并令 \(\delta\) 趋零可得结论。

所以即使有理部分在每个固定局部域里趋于零，它在不断出现的新素数处有极大的整体代价。其有限阿代尔坐标不能趋于零，因为最终进入 \(\prod_p\mathbb Z_p\) 是这种收敛的必要条件。


