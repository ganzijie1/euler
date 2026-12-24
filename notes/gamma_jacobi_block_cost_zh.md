# 窄阶区间的整数投影必须付出的代价

设 \(w_k\) 为整数，支于 \([J-d,J]\subset[0,N]\)，\(d=o(N)\)。令 \(S=\sum w_k\ne0,\ A=\sum w_k(H_N+H_k)\)。则一致有
\[
 \log |S|+\log\operatorname{den} A\ge N-o(N).
\]

固定 \(0<\epsilon<1\)。对 \(\epsilon N<p\le N\) 的素数，只有当某个 \(1\le l\le1/\epsilon\) 满足 \(lp\in(J-d,J]\) 时，\(\lfloor k/p\rfloor\) 才可能在支撑上变化。例外素数的对数之和为 \(o_\epsilon(N)\)，这是素数定理对有限个长度 \(o(N)\) 的区间的推论。对其余素数有
\[
 pA\equiv S(H_{\lfloor N/p\rfloor}+H_{\lfloor J/p\rfloor})\pmod p .
\]
括号只取有限多个正有理数值，故充分大时为单位。于是每个这样的素数都整除 \(S\operatorname{den} A\)。令 \(\epsilon\downarrow0\) 即证。

## 对指定零点的影响

[指定节点递推](gamma_jacobi_roots_zh.md)的原始 \(S=N^{\underline d}\) 在 \(d=o(N)\) 时仅含对数总量 \(o(N)\) 的不同素因子。事实上高于 \(\epsilon N\) 的素因子必须在上述同类短区间中，低于该界的贡献至多 \((\epsilon+o(1))N\)。因此即使约去权重的最大公因子，调和投影的分母对数仍为 \(N+o(N)\)，上界由最小公倍数得到。

更一般地，若所有非零项的 \((-1)^kw_k\) 同号，则正权积分的绝对值至少为
\[
 \frac{|S|\,2^{-N}}{O(N^2\log^2 N)}.
\]
这是在 \(y\in[1/2,1/2+1/(4N)]\) 上积分所得，各单项绝对值至少为常数乘 \(2^{-N}\)，而 \(y\omega_N(y)\gg1/(N\log^2N)\)。清除调和投影分母后此下界至少为 \(\exp((1-\log2-o(1))N)\)。因此任何窄阶同号构造即使消去了全部对数，也达不到趋零要求。

## 多个区间

若支撑分成固定的 \(r\) 个宽度 \(o(N)\) 的区间，置每段权重和为 \(S_i\)，右端点为 \(J_i\)。当 \(A\) 为整数时，除去对数总量 \(o_\epsilon(N)\) 的例外，所有 \(p\in(\epsilon N,N]\) 都要求
\[
 \sum_i S_i(H_{\lfloor N/p\rfloor}+H_{\lfloor J_i/p\rfloor})\equiv0\bmod p.
\]
这一形式允许不同区间的和互相补偿。上述单区间下界不能直接用于多区间。

