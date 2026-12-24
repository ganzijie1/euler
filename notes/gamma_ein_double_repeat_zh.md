# 重复零点对虚周期提取的改进

沿用[虚周期提取](gamma_ein_double_period_zh.md)。设 \(0<\beta<1\) 固定，各 \(P_j\) 的总次数、系数绝对值之和的对数均至多 \(L^\beta\)。令 \(M\) 是各 \(B_j\) 在 0 的共同消失阶，即最小消失阶。若 \(1\le s=o(\log L)\)，则
\[
 M\ge\left(\frac{12}{1+7\beta}-o(1)\right)
 \frac{L}{\log L}\log\left(\frac{\log L}{s+1}\right).
\]

## 首个非零系数的分母

写 \(x=e^w-1\)，\(D=\lfloor L^\beta\rfloor\)。若 \(D<n\le L\)，第 \(n\) 个系数的公分母对数至多
\[
 \frac n3(\log n+\log D)+O(n).
\]
事实上各 \(F_j\) 求和指标总和至多 \(N=\lfloor n/3\rfloor\)。阶乘部分共用 \(N!\)。对额外的指标分母，\(p>N/D\) 时用 \(v_p(N!)\) 作上界，求和为 \(N\log D+O(N)\)（\(D\ge N\) 时直接用全阶乘）。对 \(p\le N/D\) 用所有指标乘积的对数上界 \(D\log(1+N/D)\)，再乘素数个数给 \(O(N)\)。

## 除去整列零点

由前文的初步估计可设 \(D<M<L\)。取
\[
 R=\frac{1-\beta}{2}\log L-2\log\log L.
\]
在 \(|\Re w|\le R\) 内，各 \(B_j\) 的对数模至多 \(o(L)\)。每个 \(B_j\) 在 \(2\pi i\mathbb Z\) 上均至少有 \(M\) 重零，故
\[
 C_j(w)=B_j(w)/(2\sinh(w/2))^M
\]
整且绝对值周期。在两条竖边上其对数模至多 \(-MR/2+o(L)\)，因为 \(|2\sinh(w/2)|\ge e^{R/2}(1-e^{-R})\)。由模的周期性及最大模原理，整个条带满足同一界。

令 \(A_*(w)=\sum w^j C_j(w)\)，它在零点至少消失 \(L-M\) 阶。用前文的条带 Schwarz 估计作用于 \(A_*(w)/(2R+w)^s\)，在 \(s+1\) 个最近的周期点上使用
\(C_j(2\pi i k)=(-1)^{kM}C_j(0)\)，再用插值得
\[
 \log|C_j(0)|\le -MR/2-(L-M)\log\left(\frac{\log L}{s+1}\right)+O_\beta(L).
\]
取一个非零的 \(C_j(0)\)。它是 \([x^M]B_j\)，故有前述分母下界。将两界合并，
\[
 L\log\left(\frac{\log L}{s+1}\right)
 \le \left(\frac{1+\beta}{3}-\frac{1-\beta}4+o(1)\right)M\log L+O_\beta(L).
\]
左侧除以 \(L\) 趋于无穷，得到结论。
