# 正积分给出的横向距离

采用[四矩检验](gamma_bessel_moment_zh.md)的记号，定义
\[
 a=I_0(1),\quad
 d=\frac{K_0(1)}{I_0(1)}-\frac{K_0(2)}{I_0(2)}
   =\int_1^2\frac{ds}{s I_0(s)^2}>0,\qquad c=ad/2.
\]
积分等式由两种贝塞尔解的 Wronskian 得出。设 \(\delta_n=X_n+2\gamma B_n+C_n^*\)，则对 \(0\le i\le3\)
\[
 (\delta_n)_i\sim c n^{i-2}/P_n,\qquad (B_n)_i\sim a(-n)^iP_n.
\]

## 首项

由正极点留数，置 \(r=n+1+j,\ q_r=((r-1)!/(j!(r+n)!))^2\)，则
\[
 (\delta_n)_i=\sum_{j\ge0}q_r r^i
 \left[2(H_{r+n}-H_{r-1}+H_j-H/I)-i/r\right].
\]
固定 \(j\) 时 \(P_n n^2 q_r\to4^{-j}/(4(j!)^2)\)，括号趋于 \(2(\log2+H_j-H/I)\)。又 \(H_{r+n}-H_{r-1}\le1\)，归一化后由 \(O((j+2)^4/(j!)^2)\) 控制，故可逐项取极限，得到 \(c\)。另一式按 \(k=n-j\) 用同一方法。

## 横向最短距离

固定 \(\epsilon>0\)，对正整数 \(b\le P_n^{2/3-\epsilon}\) 一致有
\[
 \min_{y\in\mathbb R}\|bX_n-yB_n\|_{\mathbb Z}
 =(ad+o(1))\,b/P_n .
\]
事实上由[投影格下界](gamma_bessel_projection_zh.md)，离开整数直线的格点至直线的距离至少 \(P_n^{-1/3-o(1)}\)，而 \(b\delta_n\) 的大小至多 \(P_n^{-1/3-\epsilon+o(1)}\)。所以只需计算 \(\min_y\|b\delta_n-y B_n\|_\infty\)。上界取 \(y=b(\delta_n)_3/(B_n)_3\) 抵消末项。第二次矩上的剩余为 \((2c+o(1))b/P_n\)，前两项更小。下界由
\[
 b\frac{|(\delta_n)_2(B_n)_3-(\delta_n)_3(B_n)_2|}
 {|(B_n)_3|+|(B_n)_2|}
\]
直接得到。

若 \(2b\gamma\) 是整数，实际距离满足
\(\|bX_n\|_{\mathbb Z}\sim c b n/P_n\)。因此横向正下界比排除有理性所需的大小少一个约 \(n/2\) 的因子。即使保留正积分的符号，仍需控制沿 \(B_n\) 的分量。

[独立数值核验](verify_gamma_bessel_offset.py)比较由四列转移和正极点求和得到的误差。在 \(n=1,5,20,60,150\) 的四个方向上，数值差乘 \(P_n\) 的绝对值均低于 \(10^{-55}\)。该核验使用浮点数。
