# 相邻尺度的 Bernoulli 截断能同时约去多少个 2

本文用 [OpenAI 曲线周期的整数子空间定理](https://github.com/openai/math/blob/2c4c41bc28c6b9ea621a8ca587988cfff55c269c/lean/OAI/NumberTheory/Transcendence/CurvePeriods/ApproximationAndSubspace.lean#L170-L186)。令 \(N=2^k\)，\(m\in\{N,2N\}\)，用偶数阶
\[
 U_{m,h}=H_m-\frac1{2m}+\sum_{j=1}^{h/2}\frac{B_{2j}}{2j m^{2j}}.
\]
对每个 \(m\)，取任意整数权重 \(w_{m,h}\)，支集在 \(h=2N+o(N)\)，且
\[
 \sum_h|w_{m,h}|=e^{o(N)},\quad B_m=\sum_h w_{m,h}\ne0,\quad
 V_m=\frac1{B_m}\sum_h w_{m,h}U_{m,h}.
\]
写 \(s_m=v_2(\operatorname{den}V_m)\)。则
\[
 \liminf\frac{\max(s_N,s_{2N})\log 2}{N}\ \ge\ 2\log\pi-2>0.2894.
\]
若 \(\gamma\in\mathbb Q\)，则还有单尺度下界
\[
 \liminf\frac{s_N\log 2}{N}\ge2\log\pi-2,\qquad
 \liminf\frac{s_{2N}\log 2}{N}\ge2\log(2\pi)-2 .
\]

## 证明

令 \(D\) 为两个分母的最小公倍数的奇数部分。则 \(\log D\le2N+o(N)\)。事实上调和数只需到 \(2N\) 的最小公倍数。对于 \(j\) 偶，若奇素数 \(\ell\) 满足 \(\ell-1\nmid j\)，则 \(B_j/j\) 在该处整，见[幂和证明](gamma_harmonic_adaptive_zh.md)。其余素数处的分母为 \(\ell^{1+v_\ell(j)}\)。当 \(\ell\mid j\) 时 \(\ell(\ell-1)\le j\)，所以这些附加幂的总对数至多 \(O(\sqrt N\log N)\)。最后计入两个 \(B_m\) 的代价仍为 \(o(N)\)。

由 Euler–Maclaurin 余项与 Stirling 公式，
\[
 |V_m-\gamma-\log m|\le
 \exp\left[-2N(1+\log(\pi m/N))+o(N)\right].
\]
在相邻尺度相减，得到 \(\log2\) 的有理逼近，分母 \(q=2^{\max(s_N,s_{2N})}D\) 可以不约分。记分子为 \(a\)。用无穷处两个型 \(q,q\log2-a\)，在 2 处用坐标型 \(q,a\)。因 \(\log 2\) 是曲线周期，若结论不成立，沿某个子列有
\[
 q|q\log2-a|\ |qa|_2\le 2^{\max(s_N,s_{2N})}D^2
 \exp[-2N(1+\log\pi)+o(N)]\le e^{-\epsilon N}.
\]
此时整数向量的对数高度为 \(O(N)\)。由子空间定理，某个固定有理直线上有无穷多个这样的点，与 \(a/q\to\log2\) 矛盾。

若 \(\gamma\) 有理，直接用 \((V_m-\gamma)/\log_2 m\) 逼近 \(\log 2\)。分母的额外代价为 \(o(N)\)，故同理得到单尺度下界。
