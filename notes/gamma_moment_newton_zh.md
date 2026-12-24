# 正交逼近的 Newton 系数与精确二进赋值

取[归一化递推](gamma_moment_binary_zh.md)的 \(R_n(x)\)，\(x=t^2\)。则
\[
 R_n(x)=\sum_{j=0}^n\binom nj C_j(x),\qquad
 C_j(x)=\frac{(-1)^j\prod_{i=0}^{j-1}(x+4i^2)}{((2j-1)!!)^2}.
\]
常数项 \(C_0=1\)。事实上算子
\[
 Lf(n)=4n^2(f(n)-f(n-1))-(2n+1)^2(f(n+1)-f(n))
\]
把 \(\binom nj\) 映为 \(-4j^2\binom nj-(2j-1)^2\binom n{j-1}\)。因此右边满足 \(LR=xR\) 且初值为 1。

对所有 \(j\ge1\)，
\[
 \boxed{\quad v_2(\Delta^jY_0)=v_2((j-1)!) .\quad}
\]
事实上 \(\Delta^jY_0=-\ell_0(C_j(t^2))\)，首一乘积的最高项贡献 \(m_j\)，它除以 \((j-1)!\) 为奇整数。其余第 \(j-l\) 项贡献
\[
 4^l E_l(j-1)m_{j-l},\qquad
 E_l(N)=e_l(1^2,2^2,\ldots,N^2),\quad 1\le l<j.
\]
这里 \(e_l\) 为初等对称多项式。由
\(E_l(N)-E_l(N-1)=N^2 E_{l-1}(N-1)\)，
\(E_l\) 是次数至多 \(3l\) 的整数值多项式。

设 \(r\) 是 \(j-l,\ldots,j-1\) 中最大的二进赋值。于是
\(v_2((j-1)!/(j-l-1)!)\le r+l-1\)，由逐个二次幂统计倍数得到。令 \(u\) 为 \(j-1\) 除以 \(2^r\) 的余数，则 \(u<l\)，\(E_l(u)=0\)。在二项式基展开并用 Vandermonde 公式得
\[
 v_2(E_l(j-1))\ge r-\lfloor\log_2(3l)\rfloor .
\]
因为 \(\lfloor\log_2(3l)\rfloor\le l\)，这给出每个低次项至少比最高项多一个 2 因子，证毕。

[整数核验](verify_gamma_moment_newton.py)对 \(1\le j\le256\) 比较原始递推的逐次差分、乘积公式及阶乘赋值。
