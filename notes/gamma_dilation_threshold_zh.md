# 支撑下界及小样本规律的反例

取 \(r\ge3\)，\(p\) 为不超过 \(r\) 的最大素数。则 \(p\le r<2p\)。若整数权重满足[对数约束](gamma_integer_dilation_zh.md)且 \(S=1\)，最大下标 \(M\) 必满足
\[
 M\ge p^2-p+1.
\]
因为 \(pP_r(X)\equiv(1-X)^{p-1}\equiv1+X+\cdots+X^{p-1}\pmod p\)（在 \(p\) 整系数环中），对数条件的 \(p\) 坐标乘以 \(p\) 再约化得到
\[
 0\equiv\sum_n w_n\sum_{i=0}^{p-1} v_p(n+i)\pmod p .
\]
若 \(M\le p^2-p\)，内和恒为 1，故 \(p\mid S\)。若恰到阈值，需有 \(w_M\equiv-1\bmod p\)。

[Hermite 标准形检验](check_gamma_dilation_support.py)在 \(N=3,\ 5\le r\le15\) 时，首次能实现任意两个整数投影的 \(M\) 均恰为下界。但取 \(r=51,\ p=47,\ M=2163\)，有 \(M+r-1=2213\) 为素数。对数条件在该素数处要求 \(w_M[X^{r-1}]P_r=0\)，因首项非零故 \(w_M=0\)，矛盾。这一反例只用整数运算，2213 的素性可试除到 47。

