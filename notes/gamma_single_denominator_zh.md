# 单尺度下的指数逼近代价

沿用[求导权重](gamma_polynomial_product_zh.md)，取单尺度 \(t=1/C,\ C\asymp m^A\)，令 \(D\le m^B\) 控制权重总量和节点大小，\(A>10(B+2)\)。写
\[
 P_m=\prod_x\Gamma(1+x/C)^{a_x},\qquad
 R_m=\prod_x(1+x/C)^{b_x}.
\]
有 \(\log P_m=\gamma/C+E_m\)，其中 \(E_m\ge e^{-O(m)}C^{-2m}\)，同时
\(|\log R_m-1/C|\ll D(D/C)^{4m+1}\)。

对固定正整数 \(a\)，设 \(p/q=R_m^a\) 既约。则
\[
 \log q\ge (3/2+o(1))m\log C.
\]
取 \(n=\lfloor3m/2\rfloor,\ t=a/C\)。令
\[
 D_n(z)=\sum_{j=0}^n\frac{(2n-j)!}{j!(n-j)!}(-z)^j,\quad
 Q_n=C^nD_n(t),\quad P_n=C^nD_n(-t).
\]
各系数为整数，因为它们的绝对值为 \(\binom nj(2n-j)!/n!\)。逐次分部积分得到
\[
 e^t Q_n-P_n=\frac{(-1)^n C^n}{n!}\int_0^t e^{t-x}x^n(t-x)^n dx .
\]
因此余项符号交替，\(Q_n>0\) 由交错项递减得出。相邻两项逼近分数相异。选 \(l=n\) 或 \(n+1\) 使 \(p/q\ne P_l/Q_l\)，于是
\[
 1/q\le |e^t Q_l-P_l|+Q_l|R_m^a-e^t|
 \le e^t C^l t^{2l+1}/l!+O_a(C^l(2l)^lD(D/C)^{4m+1}).
\]
第一项至多 \(C^{-3m/2+o(m)}\)，第二项的 \(C\) 底对数至多
\(\big(-5/2+(3/2+4B)/A+o(1)\big)m\)。结论成立。

若 \(\gamma=a/b\)，则
\[
 |P_m^b-p/q|\ge e^{-O(m)}C^{-2m}>q^{-3/2}
\]
对充分大 \(m\) 成立。这说明移去大幂次并在 \(1/C\) 处使用同一求导公式，所得精度依旧不足以违反指数 2 的下界。另外，此时 \(P_m\) 的一次矩为 \(-1/C\)，不再是整数。

