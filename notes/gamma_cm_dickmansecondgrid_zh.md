# 精确限制第二个积分的分母

固定整数 J 和两端直到 J 阶的整数 Taylor 系数。设 \(n\ge 6J+12\)，则任意指定整数 A 及
\[
 C\in L_{n+1}^{-1}\mathbb Z,\qquad L_m=\mathrm{lcm}(1,\ldots,m)
\]
可由次数至多 n 的整数多项式同时实现。这里 \(C(U)=\int_0^1U(t)dt\)。

先用[端点插值](gamma_cm_dickmangrowing_zh.md)指定 A。对 \(N\le n\)，记 \(F_i=t^i(1-t)^{N-i}\) 和 \(E_i=(i+1)F_i-(N-i-1)F_{i+1}\)。当 \(J+1\le i\le N-J-2\) 时，E 保留 A 和端点，且
\[
 C(E_i)=\frac1{(N+1)\binom N{i+1}} .
\]
每个 \(p^e\le n+1\) 都整除某个 \(2J+4\le N+1\le n+1\)，取最大可用倍数即可。因此这些单位分数生成所需格。

在 n 次空间内，两个矩和端点均为零的空间有实线性基
\[
 (i+2)E_i-(n-i-1)E_{i+1},\qquad J+1\le i\le n-J-3 .
\]
这由上式的相邻比值和三角性得到。按此基舍入仅将系数误差从 \(O(n)\) 增至 \(O(n^2)\)。

## 有理假设下的最优误差

采用[第二积分笔记](gamma_cm_dickmansecondmoment_zh.md)的假设和参数，令 \(D\mid L_{n+1}\)。设 \(m_k(D)\) 为固定两个整数 \(A=p k!,B=q k!\) 且 \(D C(U)\in\mathbb Z\) 时的最小像范数。则一致有
\[
 \log m_k(D)
 =\log\max\{k^{-2(L-1)k},D^{-1}\|Dqk!G\|_{\mathbb R/\mathbb Z}\}+O_L(k).
\]
下界由第二积分误差和 Markov 不等式直接得到。上界在实逼近、端点修正和调准 A 后，取离 \(qk!G\) 最近的 \(D^{-1}\mathbb Z\) 元素作为 C。加上 \(N=2J+3,\ i=J+1\) 处的 \(E_i\) 的实倍数，调准 C。因 J 为 \(4k\)，该项 C 的倒数及其像范数都至多 \(e^{O(k)}\)，所需改变量由第二积分误差控制。然后用本节的两矩舍入即可。

对 \(D_k=L_{\lfloor c k\log k\rfloor},\ c>0\)，有
\[
 \limsup_{k\to\infty}\frac{\log m_k(D_k)}{k\log k}
 =-\min\{2(L-1),c\}.
\]
由素数定理，\(\log D_k\sim c k\log k\)，故上界直接成立。令 \(T_k=D_k q k!\)，则 \(T_k\mid T_{k+1}\)，且
\(\log(T_{k+1}/T_k)=O_c(\log^2 k)\)。对无理 G，不能最终有 \(\|T_k G\|<1/(3(T_{k+1}/T_k))\)，否则相邻最近整数按相同比例增长，从而 G 有理。沿无穷多个违反此界的 k 得到相反估计。这里 G 的无理性在 \(\gamma\) 有理的假设下由 E 函数取值定理得到。
[相邻修正的整数核验](verify_gamma_cm_dickmansecondgrid.py) 覆盖 96875 组系数。
