# 中间区间的分母和约分

用[平滑多项式](gamma_cm_factwidth_zh.md)的参数，令 \(s=o(N)\)，\(a=(N-s)/2\) 为整数，
\[
 d_j=(N+1)\binom N{a+j},\quad D=\operatorname{lcm}_{0\le j\le s}d_j,\quad L=\sum_j D/d_j.
\]
则
\[
 \log D=N\log2+o(N),\qquad\log L=o(N).
\]
事实上 \(d_j/d_0=\binom{N-a}j/\binom{a+j}j\)，且
\(\binom{N-a}j\mid\binom{N-a}s\binom sj\)，所以 \(D\mid d_0\binom{N-a}s\operatorname{lcm}(1,\ldots,s+1)\)。用 \(\binom{N-a}s\le(e(N-a)/s)^s\) 及 \(d_j\ge d_0\) 即得。

令 \(c_j=d_j\int_0^1\binom sj t^j(1-t)^{s-j}F(t)\,dt\)，\(B=\sum_j\lfloor c_j\rfloor D/d_j\)。有 \(B\le D\gamma<B+L\)。当 \(s\ge1\) 时左侧也严格，因为 \(c_0\) 是有理数加非零有理数的对数乘整数。事实上
\[
 \int t^j F(t)\,dt=\gamma-H_j+\log(j+1)
\]
（积分区间为单位区间）。将 \(c_0\) 展开后，对数部分除去系数 \(d_0\) 为 \(-\int_0^\infty e^{-u}(1-e^{-u})^s du/u<0\)，所以它是非零的代数数对数，超越。

若 \(\gamma=u/v\)，则必有
\[
 \max(\gcd(B,D),\gcd(B+L,D))<vL.
\]
因为各最大公因子分别整除非零的 \(vB-uD\) 或 \(v(B+L)-uD\)。所以左侧除以 \(L\) 无界将足以推出无理性。

[区间核验](verify_gamma_cm_factgrid.py)取 \(s\) 接近 \(\sqrt N\)。\(N=8192\) 时 \(D,L\) 各有 8562、371 位二进制数字，两侧的公因子各只有 2、3 位。未见判据所需的约分。包含 \(\gamma\) 的末项通过区间函数计算，有限结果不构成独立的无理性证明。

## 两个权重时的测度判别

取 \(s=1,\ N=2n-1\)，有 \(D=n\binom{2n}n,\ L=2\)。以 \(\alpha=1-\log2\)，对实数 \(x\) 定义
\[
 B_n(x)=\lfloor D\alpha\rfloor+\lfloor D(x-\alpha)\rfloor .
\]
则 \(0<Dx-B_n(x)<2\)。对有理 \(x\)，\(\gcd(B_n(x),D)\) 有界。对几乎处处的 \(x\)，它无界。

事实上，对任意固定正整数 \(h\)，只取 \(h\mid n\) 的层次，此时 \(h\mid D\)。序列
\[
 (D/h)(x-\alpha)+\lfloor D\alpha\rfloor/h
\]
对几乎所有 \(x\) 模一均匀分布。对每个非零整数频率，前 \(M\) 项指数平均在单位区间上的平方积分由正交性等于 \(1/M\)，先沿平方数使用测度求和，再用相邻平方数间隔相对趋零补齐，并应用 Weyl 判据。模一值落在 \([0,1/h)\) 恰给出 \(h\mid B_n(x)\)。同时取可数多个 \(h\) 即得结论。

这个论证允许 \(\lfloor D\alpha\rfloor/h\) 为任意预定相移。指定 \(x=\gamma\) 时没有得到所需的分布结论。
