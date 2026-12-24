# 截断比的有限区间核验

在[截断比](gamma_floor_ein_project_ratio_zh.md)中，对 \(60\le k\le10^6\) 和所有 \(L\ge0\)，有
\[
 |R_L-\gamma|>e^{-2m},\qquad m=2^k.
\]
这是对特定有理近似族的排除。

## 定位误差的显式常数

沿用[抵消位置](gamma_floor_ein_project_cross_zh.md)中的记号。由 \(0<H_j-\log j-\gamma<1/j\) 及对相邻两整数的直接比较得 \(|t_j-\log(j/m)|\le4k/j\) 对 \(j\ge2\) 成立。对 \(j\le\sqrt m\) 用该文的 \(1+\log(m)/2-k/2<0\) 即可。因此 \(t_j<0\) 一直成立到 \(m-10k\)，从 \(m+10k\) 开始 \(t_j>0\)（用 \(\log(j/m)\ge(j-m)/j\)）。

中间条带各项正贡献总和至多 \(700k^2 w_m/m\)。令 \(s=\lfloor\sqrt m\rfloor\)，则 \(t_{m-s}\le-1/(2\sqrt m)\)，且
\[
 w_{m-s}/w_m=\prod_{j=0}^{s-1}(1-j/m)\ge1-\sum_{j=0}^{s-1} j/m\ge1/2 .
\]
所以直到 \(m+10k\) 的所有部分和均小于 \(-e^{-m}\)，因为 \(700k^2/\sqrt m<1/4\)，且最初的 \(t_0=-\gamma\) 也为负。若有 \(|R_L-\gamma|\le e^{-2m}\)，则 \(J=L+1\) 只能在此后的正尾上，且
\[
 T_J=\sum_{j\ge J}t_jw_j,\qquad
 \left|\log T_J-\log((1+k/2)/m)\right|\le 10/m.
\]
末式由 \(1/(x+1)\le e^x E_1(x)\le1/x\) 及容许的 \(e^{-m}\) 加性误差得到。

当 \(u=J-em,\ |u|\le k\)，用余项不超过 \(1/(12J)\) 的 Stirling 公式及 Taylor 公式得
\[
 |\log w_J+u+\tfrac12\log(2\pi e m)|\le 3k^2/m.
\]
对 \(i\ge0\)，令 \(r_i=w_{J+i}/w_J\)。相邻因子 \(m/(J+j)<1/2\)，且与 \(1/e\) 之差至多 \((k+j)/m\)。逐个替换因子可得
\[
 |r_i-e^{-i}|\le i2^{1-i}(k+i)/m,\quad
 |t_{J+i}-1|\le (3k+i)/m .
\]
对 \(i\) 求和便有 \(|T_J/w_J-(1-e^{-1})^{-1}|\le 30k/m\)。合并得到
\[
 \left|\log\frac{T_J}{(1+k/2)/m}-(u_0-u)\right|\le100k^2/m,\quad
 u_0=\tfrac12 k\log2-\log(1+k/2)-\tfrac12\log(2\pi e)-\log(1-e^{-1}).
\]
由于 \(|u_0|<k/2\)，取 \(J=\lceil em-k\rceil,\lfloor em+k\rfloor\) 即可夹住满足要求的整数，尾和严格递减。故必要条件是
\[
 \|e\,2^k+u_0\|\le1000 k^2 2^{-k}.
\]

## 有限检验

[区间程序](verify_gamma_floor_ein_cross.py)用 Arb 区间求出 \(e\) 在二进制小数点后的前 \(1000080\) 位。对每个下标截取所需的 80 位，补偿 \(2^{-80}\) 截断误差，代入 120 位区间精度的 \(u_0\)。全部 999941 个下标均违反上述必要条件。最小距离下界出现在 \(k=834431\)，约为 \(4.15892\cdot10^{-7}\)，容许误差除以距离下界的最大比值约为 \(4.35\cdot10^{-11}\)。
