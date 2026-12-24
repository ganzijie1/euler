# 平方下标的常数项与极点

令 \(A(n)=2H_n-H_{n^2}\)，则 \(A(n)=\gamma+1/n+O(n^{-2})\)。对任意固定素数 p 存在 \(b_p\in 1+p\mathbb Z_p\)，满足
\[
 A(p^k)=b_p(2p^{-k}-p^{-2k})+O_p(p^{2k}),
\]
这里余项符号表示赋值至少为 \(2k-O_p(1)\)。因而对每个非零有理数 r，\(A(p^k)-r\) 的赋值最终是 \(-2k\)，减去极点项后的赋值最终恰为 \(v_p(r)\)。

取[调和数插值](gamma_quantum_harmonicray_zh.md)中的 \(B_1\)。对任意正整数 m 有
\[
 B_1(m)-B_1(m-1)=\sum_{h=1}^{p-1}\frac1{p(m-1)+h}.
\]
由连续性该式在 \(\mathbb Z_p\) 上成立。把 m 换成 \(1-m\) 并用 \(h\mapsto p-h\)，右边变号。因此 \(B_1(-m)=B_1(m)\)，而 \(B_1(0)=0\)。插值公式给出
\[
 Y(x)=b_p/x+U(x),\qquad
 b_p=1+\sum_{l\ge0}p^{l+1}B_1(p^l),\qquad
 U(x)=-\sum_{l\ge0}p^{l+1} B_1(p^l x).
\]
U 为偶解析函数，在零点至少二阶消失。代入 \(2Y(x)-Y(x^2)\) 即得结论。

## 有限部分与实数极限

对任意有理系数有限和
\[
 Z(n)=c+\sum_{m=1}^M a_m H_{n^m},\qquad \sum_m ma_m=0
\]
有
\[
 \lim_{n\to\infty}Z(n)=c+\gamma\sum_m a_m,\qquad
 \lim_{k\to\infty}^{(p)}
 \left(Z(p^k)-b_p\sum_m a_m p^{-mk}\right)=c .
\]
所以要求这个空间内实极限为零的元素在一个固定素数处的有限部分也为零，就与欧拉常数无理等价。若允许任意有理函数系数，实数处趋于零的 \(1/(1+n)\) 在所有 p 处有限部分都等于 1。这说明在扩大函数空间前需要附加限制。
